# LoopSeed

[English](README.md)

**一个种子，一个循环，一个不断演化的可能性边界。**

LoopSeed 是面向自主创造与工程实践的雄心驱动 Agent 技能及 Codex 插件。你只需表达愿景，模型便围绕核心品质探索多维可能性，将点状创意连接成路径、协同关系和整体成果，在真实实践中同时提升作品与对卓越的理解。递归雄心几何拓展认知而不增加执行引擎；需要正式独立验收时，选择 One-Shotted。当前 main 基于 v0.9.0，包含尚未正式发布的技能升级。

```text
$loopseed 让玩家打完第一局，就想再开一局。
```

> 在授权范围内，把这个作品当作你负责的项目，主动发现并实现最值得追求的体验，让作品的实际表现和使用者的反馈帮助你重新审视任何既有判断，包括我和你自己的判断，并决定下一步往哪里走。

## 交给 Agent 安装或更新

将下面整段指令发给具备本地文件与 Git 操作能力的 Codex 或其他编程 Agent：

```text
请从 https://github.com/M-sea-art/loopseed 的 main 分支安装或更新 LoopSeed。
先读取 README、.codex-plugin/plugin.json 和 skills/loopseed/SKILL.md，
使用当前宿主支持的插件或技能安装方式，保留完整目录与相对引用。
已有安装先检查来源和本地修改，再安全更新，不覆盖无关配置。
仅通过宿主支持且可信的配置启用 Hooks。验证技能已被识别，报告安装
提交号、可用运行能力及不支持的功能。暂不启动 Goal，也不修改我的项目。
```

如需获取源码（克隆本身不等于安装）：

```bash
git clone --branch main https://github.com/M-sea-art/loopseed.git
```

已有干净的 LoopSeed 源码工作区，可在其中执行 `git pull --ff-only origin main`，再按需刷新宿主已注册的插件或技能。完整插件需要兼容宿主；运行时以 Python 3.11+ 为测试基准。其他 Agent 可使用技能指令及其实际支持的运行能力，不假定原生 Goal、Hooks 或独立子智能体一定可用。按需重载宿主，确认技能可发现后，再显式调用 `$loopseed`；不支持该语法的宿主可用自然语言引用已安装技能。

## 三种委托

| 你的意图 | 调用示例 | 什么时候交付 |
|---|---|---|
| 给项目一个长期愿景 | `$loopseed 让玩家打完第一局，就想再开一局。` | 模型在授权内继续寻找值得做的事。用户叫停、额度耗尽或出现确切外部阻塞时，保存进度并说明原因。 |
| 完成一个具体任务 | `$loopseed 修好读档后丢失手牌。` | 实际存档、读档，确认恢复手牌后交付。 |
| 正式验收成品 | `$loopseed one-shotted 交付可玩的切片，并独立验收存档、读档和重开。` | 对绑定版本的硬门槛和质量标杆完成独立验证，由严格模式生成验收记录。 |

## 一个入口，按需调用专业能力

`$loopseed` 也能只提供建议，例如：根据项目全局自拟十条专业指令供我选择，再综合为一条雄心指令。选择或综合本身不授权执行。

核心技能识别意图并在授权内行动；[Elevate 升维](skills/loopseed-elevate/SKILL.md) 按需融合 [Reframe](skills/loopseed-reframe/SKILL.md)、[Sharpen](skills/loopseed-sharpen/SKILL.md) 与创意发散，发现更值得追求的方向。原有独立调用（`$loopseed-elevate`、`$loopseed-reframe`、`$loopseed-sharpen`）仍然只提供建议，不新增执行引擎。[来源与致谢](ACKNOWLEDGEMENTS.md#pstack)

深度创作时，可输入 `$loopseed 运用递归雄心几何，持续追求<愿景>。` [递归雄心几何](skills/loopseed-elevate/SKILL.md#recursive-ambition-geometry-optional) 以核心品质为中心，发现互补维度并借助不同专家角度探索，将点状创意连接成路径、跨维关系与整体成果，综合为一条方向，在实质性进展后重审可能性，同时用真实证据校准模型对卓越的理解。完整十乘十探索按需启用，不产生第二套执行循环。

## 在 Codex 里接着做

运行中的 Codex Goal 可以承载跨轮工作。支持 Goal 命令时，可用 `/goal $loopseed <愿景>` 直接启动。需要跨会话时，模型在项目的 `.loopseed.md` 留下愿景、已经观察到的变化和仍值得探索的问题。下次打开时从实际作品接着判断。用户叫停或额度用尽时让出控制权。[状态和恢复约定](skills/loopseed/references/state-contract.md#vision)

## 质量方法与严格交付

实际问题需要时，模型可以选择参考标杆、独立评审或盲测。显式选择 One-Shotted 后，按完整协议检查运行中的成品、绑定代码与产物，并独立验证。已有严格任务按原协议恢复。[质量方法](skills/loopseed/references/quality-methods.md) · [中文使用指南](docs/usage-guide.zh-CN.md) · [One-Shotted 协议](skills/loopseed/references/one-shotted-mode.md)

## 本地验证

```bash
python -m json.tool .codex-plugin/plugin.json >/dev/null
find skills/loopseed/schemas skills/loopseed/templates -name '*.json' -print0 \
  | xargs -0 -n1 python -m json.tool >/dev/null
python tools/verify_usage_guide_version.py
python -m compileall -q hooks skills/loopseed/scripts tests tools
python -m unittest discover -s tests -v
```

## 更详细说明

- [同一愿景的试玩对照与可玩版本](docs/reviews/v0.9.0-playtest/README.md)
- [生产使用技巧](docs/usage-guide.zh-CN.md)
- [One-Shotted 模式](skills/loopseed/references/one-shotted-mode.md)
- [锁定后的自治规则](skills/loopseed/references/autonomy-after-lock.md)
- [状态合同](skills/loopseed/references/state-contract.md)
- [Runtime Ladder](skills/loopseed/references/runtime-ladder.md)
- [致谢](ACKNOWLEDGEMENTS.md)

## License

MIT，见 [LICENSE](LICENSE)。
