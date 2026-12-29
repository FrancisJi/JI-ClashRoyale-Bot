# Model submission: JI-1.0 (Golem Specialist)

Hello TowerBench maintainers,

I'd like to submit **JI-1.0**, a Golem Specialist by **Francis Ji**, for evaluation on the current leaderboard.

- **Open weights and MIT notices:** [JI-1.0 GitHub Release](https://github.com/FrancisJi/JI/releases/tag/v1.0.0)
- **Adapter and diagnostic instructions:** [ji_towerbench.py and submission notes](https://github.com/FrancisJi/JI/blob/main/TOWERBENCH.md). Factory `ji_towerbench:make`.
- **Specialist deck:** Evolved Inferno Dragon, Evolved Skeleton Army, Night Witch, Goblin Curse, Golem, Miner, Skeleton King, Zap. Level 11 cards and Princess towers. Engine deck and evolution flags are in [specialist.json](https://github.com/FrancisJi/JI/blob/main/specialist.json).
- **Provenance:** GolemSmash v2 by willyy5 (MIT), preserved through trainable conversion and continued training in JI Stage 10 using ordinary PPO for 1,920 simulated games. Final model is a single independent ONNX without a live teacher or a privileged input.
- **Policy:** public seat observation and legal action mask only. Preserves the WAIT probability, then samples the legal slot and placement at conditional temperature 0.25. Decisions every 5 ticks, 20-tick command delay, mask v2.
- **SHA-256:** `c04368a76cefb15acb1d5de25ef119f322279fe14d6dd43daf71d891b528e580`.
- **Historical local check:** Stage 10 local TowerBench Standard, 131 W / 49 L / 0 D, estimated 1611.8 Elo [1552.9, 1670.6], pinned crforge `00739ac` and data `17.456.261213`, using GolemSmash v1 as the only calibrated reference. The independent paired set did not establish superiority over the frozen GolemSmash v2.
- **Diagnostic:** the adapter passed all eight local checks on crforge 00739ac, on the environment page's 42266ec build, and with TowerBench Eval 0.3.0 on d2488107 (schema 5, strict). Each run checked 602 decisions with zero illegal actions. [Builds, diagnostics and fair-play checks](https://github.com/FrancisJi/JI/blob/main/diagnostics-builds.json).

Thank you for maintaining TowerBench.
