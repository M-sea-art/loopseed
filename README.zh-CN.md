<div align="center">

<img src="assets/loopseed.svg" width="100%" alt="LoopSeed" />

**[English](README.md)　·　简体中文　·　[实机对照](#同一句话两种返航)　·　[怎么用](#三种委托)　·　[安装](#让-agent-安装或更新)　·　[使用指南](docs/usage-guide.zh-CN.md)**

</div>

# LoopSeed

**给智能体一个愿景，让它在每一轮创造中，发现下一步最值得做的事。**

LoopSeed 是一套让编程智能体围绕长期愿景自主推进项目的技能。你只需说清想创造什么样的体验，不必预先列出每一步。智能体会在你授权的范围内，亲自使用作品，找出最值得突破的地方，借鉴不同领域的专业方法，把想法做出来，再放回真实场景中检验。

**每一轮尝试，也让智能体重新认识什么才算好。** 当实际表现或使用者的反馈挑战了最初的设想，智能体会重新审视双方的判断，保留有效的部分，必要时换一条路，探索起初你们都没想到的可能。

```text
$loopseed 让玩家打完第一局，就想再开一局。
```

## 同一句话，两种返航

两次独立的 Codex 会话从同一份潜水游戏出发，都收到了上面这句话。原版里，玩家把收获带回港口，下一趟出海却没什么变化。

| 玩家看到什么 | LoopSeed v0.8.1 | LoopSeed v0.9.0 |
|---|---|---|
| 捞到四块玻璃 | 回港后能看到港灯进度和最高分 | 返航按钮直接写出「返航点亮琥珀灯」 |
| 准备再出海 | 看到下一潮的收获和危险预报，沿既定航线出发 | 自己选。白沙湾首潜安全，青螺礁可捞 5–8 块，首潜有四分之一的概率遇上暗流 |

![浏览器实录，两版游戏从出海、返航到再次选路](docs/reviews/v0.9.0-playtest/first-voyages.gif)

[下载原版和两个可玩版本（ZIP）](docs/reviews/v0.9.0-playtest/playable-builds.zip) · [查看测试方法与限制](docs/reviews/v0.9.0-playtest/README.md)

每版各跑了一次，录像用相同随机种子和首潜操作。录像能看出玩家多了一次选择。玩家会不会更愿意再来一局，还要请真人试玩。

## 三种委托

可以直接说「loopseed修一下重复发奖」或「这段太硬了，LoOpSeEd」。大小写、前后位置都可以。只发「loopseed」时，若上下文里有唯一明确且仍获授权的任务，就接着做。它会自己选专业方法并检验结果。说“只评审”就只评审，引用或讨论名称不会启动任务。若宿主要求显式选择，请用 `$loopseed` 或技能菜单。

| 你的意图 | 调用示例 | 什么时候交付 |
|---|---|---|
| 给项目一个长期愿景 | `$loopseed 让玩家打完第一局，就想再开一局。` | 模型在授权内继续寻找值得做的事。用户叫停、额度耗尽或出现确切外部阻塞时，保存进度并说明原因。 |
| 完成一个具体任务 | `$loopseed 修好读档后丢失手牌。` | 实际存档、读档，确认恢复手牌后交付。 |
| 正式验收成品 | `$loopseed one-shotted 交付可玩的切片，并独立验收存档、读档和重开。` | 每项必需的硬门槛和质量标杆，都由指定的验收者对同一绑定版本记录通过后，严格模式才生成验收回执。[回执能证明什么](#verified-回执能证明什么) |

`$loopseed` 也能只提供建议，例如：根据项目全局自拟十条专业指令供我选择，再综合为一条雄心指令。选择或综合本身不授权执行。

## 让 Agent 安装或更新

将以下指令直接交给你的编程智能体；除非另有要求，默认安装到当前项目。

```text
请从 https://github.com/M-sea-art/loopseed 的 main 主线安装或更新 LoopSeed。
先阅读 AGENTS.md、核心技能及与安装有关的代码和配置。
根据当前宿主及项目选择受支持的安装方式。
完整保留四个并列的技能目录，不要只复制一个提示词。保留现有用户配置及本地修改。
安装阶段不得自动信任 Hooks、启动 Goal、修改目标作品或运行自主循环。
验证 loopseed、loopseed-elevate、loopseed-reframe、loopseed-sharpen 可被发现，
报告实际安装的源提交、路径及不支持的能力。安装本身不等于执行授权。
```

<details>
<summary>手动安装、更新与兼容性</summary>

### Codex 插件（支持本地 marketplace 的版本）

在装有较新 Codex CLI 的终端执行：

```sh
codex plugin marketplace add M-sea-art/loopseed --ref main
codex plugin marketplace list
```

在 Codex 插件浏览器（支持时使用 `/plugins`）或 ChatGPT 桌面端的本地插件市场中选择 **LoopSeed** 并安装。宿主提供 Hooks 时，单独检查并授权信任；开启新会话，确认技能可被发现。更新时使用 `codex plugin marketplace upgrade loopseed`，必要时刷新或重新安装插件，检查已安装内容是否确实更新。此仓库市场不代表已上架官方公共插件目录。

Windows 钩子依次尝试 `python`、`python3`、`py -3`。若启动失败，在宿主环境运行 `Get-Command python,python3,py -All`，确认至少一个命令能实际运行 Python 3。仅有商店别名不够。

### 其他兼容 Agent（仅安装技能）

克隆完整 main 源码，检查安装路径并使用宿主的技能安装方式。对于兼容的项目级技能加载器，可用可选的离线工具完成计划与完整拷贝校验，无需手工合并四个目录：

```sh
python tools/loopseed_setup.py --project "/path/to/project" --skills-dir .agents/skills
python tools/loopseed_setup.py --project "/path/to/project" --skills-dir .agents/skills --apply
```

根据实际宿主选择项目相对目录，例如 `.claude/skills`。第一条只读，第二条须有安装授权。工具拒绝覆盖有本地修改或冲突的技能目录，保留其他技能，并记录内容哈希供下次安全更新。使用新的可信源码重复操作即可更新。不会启用 Hooks、Goal 或生产任务；实际发现能力仍须在宿主内确认。发生冲突或中断时先检查报告路径，不要盲目删除安装收据或恢复文件。

手动安装时，将 `skills/` 下四个完整并列目录复制到项目的技能目录（Codex：`.agents/skills/`；Claude Code：`.claude/skills/`）。保留源码供查阅文档和许可证；更新前检查本地修改，只更新 LoopSeed 自身的安装目录。没有技能加载器时，显式阅读核心技能及引用文件，不要声称已经安装。

仅安装技能不会自动安装插件 Hooks；原生 Goal、子智能体、工具及终端能力取决于宿主。严格交付需使用随附 Python CLI，将文档中的 `<PLUGIN_ROOT>` 替换为实际源码或插件根目录；Git 和 Python 3.11 是已测试的前置条件。[技能安装目录参考](https://developers.openai.com/api/reference/cli) · [Codex marketplace 官方说明](https://developers.openai.com/plugins/build/plugins)

</details>

## Agent 从这里开始

用[实测指南](docs/reviews/natural-calls.md)分开核对文件、宿主发现、实际调用与结果。旧严格任务没有匹配的会话时，钩子保持静默。确认由新会话接手后，按[会话交接说明](skills/loopseed/references/state-contract.md#session-ownership)恢复，原验收条件和证据不变。

[AGENTS.md](AGENTS.md) 是跨宿主的精简入口：识别意图，读取核心技能，再按真实需要加载深层方法。用户明确要求使用 LoopSeed 时，不必先拥有原生命令或安装技能才能理解和应用核心方法。入口还提供复用原有状态判定的只读恢复命令，不依赖宿主 Hooks。

## 从问题找方法

| 你遇到的问题 | 先查什么 |
|---|---|
| “岔路很多，走起来却一样。” | [生成系统](skills/loopseed/references/cognitive-primitives-catalog.md#generative-systems-and-cross-domain--生成系统与跨学科) · 固定队伍和地图，比较两条路上最划算的打法。 |
| “玩家找不到返航按钮。” | [交互设计](skills/loopseed/references/cognitive-primitives-catalog.md#interaction-and-product--交互与产品) · 先看玩家有没有发现按钮，再问他以为按下去会发生什么。 |
| “重试一次，奖励发了两遍。” | [工程与并发](skills/loopseed/references/cognitive-primitives-catalog.md#engineering-concurrency-and-logic--工程并发与逻辑) · 用同一个请求编号查入账记录，区分重复写入和重复提示。 |

## 认知演化

> “有玩家说，跳过开箱动画，手气会更好。”

先把掉率放在一边。从同一份存档出发，完整播放一次，再跳过一次。把两次的发奖记录、背包变化和下一次抽取放在一起看。

| 观察到什么 | 下一步查什么 |
|---|---|
| 同一次开箱触发了两次回调 | 背包里到底多了一件，还是只多弹了一条提示？ |
| 这次奖励一样，下次抽取却变了 | 动画和抽奖是否共用了同一串随机数？ |
| 发奖记录、背包和后续结果都一样 | 跳过之后，玩家还能看清自己拿到了什么吗？ |

一次回放能发现结果有变化。要判断“手气更好”，还得让两组有同样多的抽取机会，换多组种子比较。问题只差几个字，验证方法就变了。

LoopSeed 会按需要组合[认知原语](skills/loopseed/references/cognitive-primitives.md)，从[双语种子库](skills/loopseed/references/cognitive-primitives-catalog.md)和[游戏打磨实例](skills/loopseed/references/game-polish.md)中选取能改变判断的概念。原因明确时直接处理。一次成功的经验要换个场景再试，才值得推广。[查看对照评测和局限](docs/reviews/intent-elevation-behavior.md#cognitive-evolution-checks)

```text
$loopseed 新玩家到了第一个岔路口就不想再走了。请给我一个能查明原因的实验，只给建议。
```

感谢 **[Meta Alchemist（@meta_alchemist）](https://x.com/meta_alchemist/status/2132415643630579765)** 撰写的 95 个游戏开发术语指南，启发了这次升级。[完整致谢与来源](ACKNOWLEDGEMENTS.md#game-development-vocabulary)

### 同一个错误又出现了怎么办？

LoopSeed 会[试着改变自己的做法](skills/loopseed/references/ambition-evolution.md#test-a-method-change)。比如，排查弟子睡歪了，只看位置一节就够。但弟子一上床画面就卡住，还得查时序。新方法要能处理这两种情况，才值得沿用。已有的项目笔记可以顺手记下这个例外。这里借鉴了 [Harness²](https://github.com/google-research/harness2)，无需安装服务或增加固定步骤。

有可重复的本地检查时，[内置 Python 函数](skills/loopseed/scripts/loopseed_probe.py)会先测原方法，再复测上次有效的组合。组合失效就拆开试，默认不写文件。[十项回放实测](docs/reviews/method-replay.md)列出了收益和退步。

单个改动解决不了问题时，[当前模型](skills/loopseed/references/ambition-evolution.md#host-proposals)可以根据实测结果提出组合、调整方案。旧方法更好就保留。[真实开发对照](docs/reviews/host-replay.md)记录了普通算法胜出的案例。

## 在 Codex 里接着做

运行中的 Codex Goal 可以承载跨轮工作。支持 Goal 命令时，可用 `/goal $loopseed <愿景>` 直接启动。需要跨会话时，模型在项目的 `.loopseed.md` 留下愿景、已经观察到的变化和仍值得探索的问题。下次打开时从实际作品接着判断。用户叫停或额度用尽时让出控制权。[状态和恢复约定](skills/loopseed/references/state-contract.md#vision)

## 质量方法与严格交付

实际问题需要时，模型可以选择参考标杆、独立评审或盲测。显式选择 One-Shotted 后，按完整协议检查运行中的成品、绑定代码与产物，并把验收指派给实现负责人以外的验收者。已有严格任务按原协议恢复。[质量方法](skills/loopseed/references/quality-methods.md) · [中文使用指南](docs/usage-guide.zh-CN.md) · [One-Shotted 协议](skills/loopseed/references/one-shotted-mode.md)

### VERIFIED 回执能证明什么

- **能证明：** 每个必需关口都有通过记录，且对应同一个提交和同一份产物。命令类关口，记录中的命令确实运行过，退出码为 0。人工或视觉类关口，证据文件存在，并保存了哈希。
- **不能证明：** 检查真的测到了写下的验收标准。只打印 `verified` 的脚本，退出码同样是 0。验收者名字由运行 CLI 的一方填写，必须与实现负责人不同，但系统不认证背后是谁。

采信回执前，先看记录里的命令和证据，再确认每项检查遇到已知的坏版本时会失败。

<details>
<summary>深入了解愿景、升维与自主探索</summary>

> 在授权范围内，把这个作品当作你负责的项目，主动发现并实现最值得追求的体验，让作品的实际表现和使用者的反馈帮助你重新审视任何既有判断，包括我和你自己的判断，并决定下一步往哪里走。

## 一个入口，按需调用专业能力

核心技能识别意图并在授权内行动；[Elevate 升维](skills/loopseed-elevate/SKILL.md) 按需融合 [Reframe](skills/loopseed-reframe/SKILL.md)、[Sharpen](skills/loopseed-sharpen/SKILL.md) 与创意发散，发现更值得追求的方向。原有独立调用（`$loopseed-elevate`、`$loopseed-reframe`、`$loopseed-sharpen`）仍然只提供建议，不新增执行引擎。[来源与致谢](ACKNOWLEDGEMENTS.md#pstack)

深度创作时，可输入 `$loopseed 运用递归雄心几何，持续追求<愿景>。` [递归雄心几何](skills/loopseed-elevate/SKILL.md#recursive-ambition-geometry-optional) 以核心品质为中心，发现互补维度并借助不同专家角度探索，将点状创意连接成路径、跨维关系与整体成果，综合为一条方向，在实质性进展后重审可能性，同时用真实证据校准模型对卓越的理解。完整十乘十探索按需启用，不产生第二套执行循环。

## 内生雄心：默认生长，不必反复提示

一个已授权的愿景，天然包含挑战旧上限、化繁为简、主动反证、重审方案和提高品质标准的雄心。不必再逐轮输入“100倍”“无限时间”“顶级品质”。模型自主寻找最有价值、能够验证的机会，并在创造中改善自身的工作方式。雄心默认存在，方法按需选择；具体任务保持边界。这是探索方向，而非数值提升、全宿主兼容或无授权后台运行的保证。

[Ambition Evolution · 雄心进化](skills/loopseed/references/ambition-evolution.md) 让模型在值得探索时挑战人类与自身的旧能力估计，寻找真正的瓶颈，用可检查的实验发现更大或结构不同的可能性。探索规模随验证能力和实际资源调整；实验不等于永久功能，失败可以沉淀为可重试的知识。仍然是原来的一个愿景循环，不增加指令、执行引擎或验收协议。

## 自主创造与选择：不必等待人类逐轮决定

已授权的愿景默认委托日常创意和技术路线判断。下一步明确时直接行动；方向不确定时，发现机制真正不同的候选，选择最小但能区分优劣的实验，比较真实结果，自主整合胜者或淘汰失败路线。[自适应探索与选择](skills/loopseed/references/ambition-evolution.md#adaptive-exploration-and-selection) 串联认知原语、升维、宿主实际支持的独立工作者、已有质量 Ratchet 和经验沉淀。保留不同机制的有用经验，而非制造多个竞争目标或一堆永久功能。不新增蜂群引擎、状态、权限，不绕过严格验收。

</details>

## 更详细说明

- [同一愿景的试玩对照与可玩版本](docs/reviews/v0.9.0-playtest/README.md)
- [生产使用技巧](docs/usage-guide.zh-CN.md)
- [One-Shotted 模式](skills/loopseed/references/one-shotted-mode.md)
- [锁定后的自治规则](skills/loopseed/references/autonomy-after-lock.md)
- [状态合同](skills/loopseed/references/state-contract.md)
- [Runtime Ladder](skills/loopseed/references/runtime-ladder.md)
- [致谢](ACKNOWLEDGEMENTS.md)

<details>
<summary>维护者验证命令</summary>

## 本地验证

```bash
python -m json.tool .codex-plugin/plugin.json >/dev/null
find skills/loopseed/schemas skills/loopseed/templates -name '*.json' -print0 \
  | xargs -0 -n1 python -m json.tool >/dev/null
python tools/verify_usage_guide_version.py
python tools/verify_skill_version.py --base origin/main
python -m compileall -q hooks skills/loopseed/scripts tests tools
python -m unittest discover -s tests -v
```

</details>

## License

MIT，见 [LICENSE](LICENSE)。
