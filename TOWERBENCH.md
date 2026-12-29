# 申请 TowerBench 专项评测

TowerBench 要求参赛模型的权重可以公开下载。先发布 GitHub 或 Hugging Face 模型，再完成本机 towerbench test，并把发行链接发到 [TowerBench 官方 Issues](https://github.com/ofthevalley/towerbench/issues)。官网也提供邮件入口。[官网提交说明](https://ofthevalley.cc/towerbench/#how-do-i-submit-my-model) · [工具诊断及提交说明](https://github.com/ofthevalley/towerbench-eval#official-leaderboard-submissions)

## 验证发行适配器

1. 在 GitHub Release 下载 JI-1.0.onnx，把它放到 ji_towerbench.py 同一目录。用 SHA-256 核对清单，或设置 JI_ONNX_PATH 指向文件。
2. 预先安装 [crforge 和授权数据表](https://github.com/voonhous/crforge)。安装本目录 requirements.txt 的依赖。
3. 在适配器目录运行诊断。若 crforge 安装或数据目录没有被自动发现，附加 `--install <env 安装目录> --tables <已有数据表目录>`。在已经缓存正式快照时可加 `--offline`。

~~~bash
python3 -m pip install -r requirements.txt
python3 -m towerbench test --bot ji_towerbench:make --deck specialist.json --diagnostics
~~~

第十阶段本地评测锁定 crforge 00739ac，数据 17.456.261213。官网当前公布的引擎是 42266ec，同数据版本。[TowerBench 当前环境](https://ofthevalley.cc/towerbench/evaluation.html)发布适配器已在历史引擎 00739ac、官网环境页面公布的 42266ec，以及公开评测工具 0.3.0 当前固定的 d2488107 上通过全部八项本地诊断。后者使用 schema 5，严格模式通过，602 次决策没有非法动作，并通过隐藏牌序不变性检查。[实际构建与诊断](diagnostics-builds.json)

最新工具的诊断文本会显示其固定规格 d2488107，诊断清单另列实际传入的已构建引擎。提交时附清单供维护者复验。

## Generalist 通用评测

用同一份 JI-1.0.onnx，评测命令省略 `--deck`。双方由 TowerBench 分配快照中的卡组。这项评测不需要另一份权重。固定快照的本地 Standard 结果为 **1561.3**（95% 区间 1506.0–1616.6），180 局 94 胜、86 负、0 平。[结果与固定协议](local-generalist-standard.json) · [逐局结果](generalist-standard-games.csv)

复跑时使用结果所列的 crforge 与评测工具提交，安装对应本机数据表，再指定同一快照。下面是该次评测的计分参数，补上 `--install` 与 `--tables` 可指向本机固定安装。

~~~bash
towerbench eval --bot ji_towerbench:make --budget standard \
  --opponents golemsmash-v1 --seed 319121097 \
  --offline --snapshot 17.456.261213-20261221 --out ./ji-generalist
~~~

## 建申请 Issue

- **标题**　`Model submission: JI-1.0 (Golem Specialist and Generalist)`
- **内容**　使用同目录的 [英文申请正文](TOWERBENCH-ISSUE.md)。已填入 GitHub Release、适配器、卡组、MIT 归属和公开诊断链接。
- **确认**　打开 [新建 TowerBench Issue](https://github.com/ofthevalley/towerbench/issues/new) 并发送。结果由维护者运行榜单赛程后发布。两项本地单参考结果均附复现协议。
