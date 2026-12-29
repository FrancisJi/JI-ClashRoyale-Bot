"""Public-observation TowerBench adapter for the frozen JI-1.0 release.

SPDX-License-Identifier: MIT
© 2026 Francis Ji. GolemSmash v2 by willyy5 (MIT) supplies the pretrained weights.
The wait gate and two tempered draws preserve JI's Stage 10 evaluation behavior.
"""
import hashlib
import os
from pathlib import Path

import numpy as np
import onnxruntime as ort
from towerbench.bots import Bot
from towerbench.vocab import id_positions, load_vocabulary, proxies_for, translation

MODEL_SHA256 = "c04368a76cefb15acb1d5de25ef119f322279fe14d6dd43daf71d891b528e580"
MODEL_VOCAB = "17.456.261210"
TILES = 576
SLOTS = 4
FIRST_ABILITY = 1 + SLOTS * TILES
TEMPERATURE = 0.25


def _draw(logp, legal, rng):
    indices = np.flatnonzero(legal)
    logits = np.asarray(logp[indices], dtype=np.float64) / TEMPERATURE
    weights = np.exp(logits - logits.max())
    cdf = np.cumsum(weights)
    position = np.searchsorted(cdf, max(float(rng.random()), 1e-12) * cdf[-1], side="right")
    return int(indices[min(position, len(indices) - 1)])


def sample(first, tiles, mask, rng):
    """Sample WAIT, a legal card/tile or a legal champion button."""
    grid = mask[1:FIRST_ABILITY].reshape(SLOTS, TILES)
    legal_slot = np.concatenate((grid.any(axis=-1), mask[FIRST_ABILITY:]))
    if not legal_slot.any():
        return 0
    wait = np.clip(np.exp(np.float64(first[0])), 0.0, 1.0)
    if rng.random() < wait:
        return 0
    slot = _draw(first[1:], legal_slot, rng)
    if slot >= SLOTS:
        return FIRST_ABILITY + slot - SLOTS
    tile = _draw(tiles[slot], grid[slot], rng)
    return 1 + slot * TILES + tile


class JI10(Bot):
    max_batch = 16
    needs_fields = False
    hidden_reads = []

    def __init__(self, weight_file):
        self.name = "JI-1.0"
        self.digest = MODEL_SHA256
        self._rng = {}
        weight = weight_file.read_bytes()
        if hashlib.sha256(weight).hexdigest() != MODEL_SHA256:
            raise ValueError("JI-1.0.onnx SHA-256 does not match the release")
        opts = ort.SessionOptions()
        opts.intra_op_num_threads = 1
        opts.inter_op_num_threads = 1
        self._net = ort.InferenceSession(weight, sess_options=opts, providers=["CPUExecutionProvider"])
        if {inp.name for inp in self._net.get_inputs()} != {"observations", "masks"}:
            raise ValueError("Expected a seat-only policy with no privileged inputs")

    def bind(self, vector, registry=None):
        metadata = vector.metadata
        cfg = metadata["config"]
        if (vector.schema.seat_ints != 7024 or vector.schema.first_ability != FIRST_ABILITY
                or vector.schema.play_delay_ticks != 20 or int(cfg["decision_ticks"]) != 5
                or int(cfg["level"]) != 11 or int(cfg["tower_level"]) != 11
                or int(metadata["mask_version"]) != 2):
            raise ValueError("JI-1.0 requires the crforge 7024-int ABI, 11/11 levels, 5/20 ticks and mask v2")
        self._view = vector
        self._columns = id_positions(vector.schema)
        if len(self._columns) != 247:
            raise ValueError("Unexpected vocabulary column count")
        names = load_vocabulary(MODEL_VOCAB)["names"]
        self._map, _ = translation(vector.vocabulary, names, proxies_for(vector.data_version, MODEL_VOCAB))
        self._rng.clear()

    def begin(self, env, seat, game):
        self._rng[int(env), int(seat)] = game.rng

    def end(self, env, seat):
        self._rng.pop((int(env), int(seat)), None)

    def act(self, envs, seats):
        envs = np.asarray(envs)
        seats = np.asarray(seats)
        masks = self._view.masks[envs, seats].astype(bool)
        rows = np.flatnonzero(masks[:, 1:].any(axis=1))
        moves = np.zeros(len(envs), dtype=np.int32)
        if not len(rows):
            return moves
        live_envs = envs[rows]
        live_seats = seats[rows]
        obs = np.array(self._view.observations[live_envs, live_seats], dtype=np.int32, order="C", copy=True)
        ids = obs[:, self._columns]
        defined = (ids >= 0) & (ids < len(self._map))
        ids[defined] = self._map[ids[defined]]
        obs[:, self._columns] = ids
        first, tiles = self._net.run(["first_logp", "tile_logp"], {"observations": obs, "masks": masks[rows]})
        for j, (env, seat, row) in enumerate(zip(live_envs, live_seats, rows)):
            moves[row] = sample(first[j], tiles[j], masks[row], self._rng[int(env), int(seat)])
        return moves


def make():
    override = os.environ.get("JI_ONNX_PATH")
    path = Path(override).expanduser() if override else Path(__file__).with_name("JI-1.0.onnx")
    return JI10(path)
