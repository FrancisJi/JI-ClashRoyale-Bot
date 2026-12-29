# JI-1.0

An offline Clash Royale research agent by Francis Ji. The release is a Golem Specialist derived from [GolemSmash v2 by willyy5](https://huggingface.co/willyy5/GolemSmash). JI contributed a verified trainable conversion and the Stage 10 ordinary PPO run with 1,920 simulated games, seed 681419. The single ONNX policy runs independently and takes the public seat observation and legal action mask.

**[Download the frozen ONNX and research materials](https://github.com/FrancisJi/JI/releases/tag/v1.0.0)**

![JI research roadmap](figures/01-research-roadmap.png)

## Evaluation

| Evaluation | JI-1.0 | Frozen GolemSmash v2 |
| --- | --- | --- |
| Historical local Specialist Standard, 180 games per model | 131 W / 49 L / 0 D. 1611.8 Estimated Elo [1552.9, 1670.6] | 125 W / 55 L / 0 D. 1585.8 [1528.9, 1642.8] |
| Independent paired holdout, 320 games per model | 203 W / 117 L / 0 D | 205 W / 115 L / 0 D |

The historical Standard estimate uses GolemSmash v1 as the only reference. The paired holdout difference is −0.63 percentage points, 95% CI [−4.69, +3.44]. The evidence does not establish a stable advantage over the pretrained baseline. TowerBench maintainers determine the live leaderboard score. [Local historical record](local-standard.json) · [Protocol and provenance](model-card.json) · [TowerBench methodology](https://ofthevalley.cc/towerbench/evaluation.html)

## Generalist Standard

On 2026-12-29, the same frozen JI-1.0 ONNX scored **1561.3 local Estimated Elo** (95% CI 1506.0–1616.6) with **94 W / 86 L / 0 D** over 180 games. TowerBench assigned decks to both sides from the historical meta snapshot, and JI-1.0 used 17 distinct decks. The evaluator flagged one 10-elixir stall. All 180 games are included. The specialist run kept JI-1.0 on its Golem deck. Both runs used the same simulator revision, snapshot and single reference, GolemSmash v1. The two estimates describe different deck conditions and the public leaderboard runs its own evaluation. [Protocol and deck-level results](local-generalist-standard.json) · [Paired game records](generalist-standard-games.csv)

## Run the adapter

1. Install [crforge](https://github.com/voonhous/crforge) and its Python environment with game tables you are permitted to use. Install the Python dependencies with `python3 -m pip install -r requirements.txt`.
2. Download `JI-1.0.onnx` from the release and put it beside `ji_towerbench.py`, or set `JI_ONNX_PATH`. The adapter verifies the hashed model bytes at load time.
3. Run the local, seat-swapped diagnostics with the pinned Specialist deck.

~~~bash
towerbench test --bot ji_towerbench:make --deck specialist.json --diagnostics
~~~

The policy samples the original WAIT gate, then samples legal cards and placements at conditional temperature 0.25. The reference configuration is level 11 cards and Princess Towers, five-tick decisions, a 20-tick command delay and mask v2. [Deck and evolution flags](specialist.json) · [Diagnostic instructions and build notes](TOWERBENCH.md)

## 研究材料

发行页附两份中文 Word（技术档案与外行介绍）、10 页演示及四图资料。项目从绿胖电车脚本学习开始，经联合策略、女皇亡灵巨人独立学生、Everlight 试点、GolemSmash 可训练化以及第 7–11 阶段的强化学习与价值研究，冻结到石头人 JI-1.0。[发行附件](https://github.com/FrancisJi/JI/releases/tag/v1.0.0) · [图表](figures/)

## License and attribution

JI inference code is MIT. JI-1.0 weights preserve the MIT copyright and permission notice of upstream GolemSmash v2. The adapter calls the separately licensed TowerBench API. Original simulator and table files are obtained separately. [JI MIT license](LICENSE) · [Upstream MIT notice](LICENSE-GolemSmash) · [TowerBench Eval MIT notice](LICENSE-towerbench-eval)

JI is an unofficial fan research project. It uses offline simulation and is not affiliated with Supercell.
