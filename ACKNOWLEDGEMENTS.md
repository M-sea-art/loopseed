# Acknowledgements / 致谢

LOOPSEED One‑Shotted mode was shaped by studying the engineering pattern demonstrated in [mshumer/Claude-of-Duty](https://github.com/mshumer/Claude-of-Duty).

Special thanks to **Matt Shumer** and the contributors behind that public demonstration. Its most important lesson was not a single prompt or a specific game implementation, but the combination of:

- one human authorization that starts a longer autonomous run;
- an explicit architecture and ownership contract;
- repeatable, evidence-producing verification tools;
- independent critics rather than builder self-approval;
- repair or rollback after failed gates;
- honest, fail-closed completion criteria.

LOOPSEED generalizes those ideas into a project-agnostic, economy-oriented completion protocol for Codex. It is an independent implementation: no Claude-of-Duty game code or assets are included, and this project is not affiliated with or endorsed by Matt Shumer, Anthropic, or the Claude-of-Duty project.

We also thank the wider open-source agent, software-testing, and autonomous-coding communities whose work continues to improve reliable long-running AI workflows.

---

LOOPSEED 的 One‑Shotted 模式，受到公开项目 [mshumer/Claude-of-Duty](https://github.com/mshumer/Claude-of-Duty) 所展示工程方法的直接启发。

特别感谢 **Matt Shumer** 以及参与该公开演示的贡献者。我们学习的重点并不是某一句提示词或某个 FPS 的具体实现，而是以下完整机制：

- 一次人类授权，启动持续的自主执行；
- 明确的架构合同与所有权边界；
- 可重复、能产出直接证据的验收工具；
- 由独立评审者验收，而不是实现者自我批准；
- Gate 失败后的修复或回滚；
- 诚实、严格、默认拒绝虚假完成的终局标准。

LOOPSEED 将这些思想泛化为面向不同项目、强调经济性与减少重复提示的 Codex 完成协议。它是一个独立实现：仓库中不包含 Claude-of-Duty 的游戏代码或资产，也不代表 Matt Shumer、Anthropic 或 Claude-of-Duty 项目的官方关联或背书。

同时感谢更广泛的开源智能体、软件测试与自主编程社区，为可靠的长任务 AI 工作流提供了持续积累。

## pstack

The LoopSeed Reframe and Sharpen skills adapt [pstack's original skills](https://github.com/cursor/plugins/tree/main/pstack/skills) by Lauren Tan (Poteto), licensed under MIT. The original notice is preserved in [licenses/pstack-MIT.txt](licenses/pstack-MIT.txt). Source blob SHAs: Reframe `57a219851a939cfb1ee46ed74b20a5196a983539`, Sharpen `2a03402b704012a626e9351b4db9c05cfd3afd20`. LoopSeed adds optional integration with its own authorization and evidence rules. No upstream endorsement is implied.

LoopSeed 的 Reframe 与 Sharpen 改编自 Lauren Tan (Poteto) 的 pstack 技能，保留 MIT 许可与署名，并加入 LoopSeed 自己的授权边界及证据规则。

## Intent Elevation / 升维

The four-dimensional framing draws on Felix Rieseberg's [How to be more ambitious: A tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) and the owner's Intent Elevation v2 research notes dated 2026-11-04. LoopSeed integrates the ideas with pstack's methods and its existing authorization and evidence protocol. The integration is our synthesis, not an upstream implementation or endorsement.

## Cognitive Primitives / 认知原语

The owner's December 2026 discussion of Lauren Tan (Poteto)'s public-post ideas about learning new technical vocabulary and asking for unusually ambitious outcomes inspired this direction. The starter catalog and discovery method are LoopSeed's own synthesis, extending the already attributed pstack Reframe/Sharpen integration. Example challenges and cross-domain transfers are original proposals, not quotations, verified gains or upstream endorsement. The supplied screenshots were not independently authenticated or republished.

认知原语方向受到项目所有者与 Poteto 关于学习专业词汇、提出大胆目标的公开帖文讨论启发。方法与种子库为 LoopSeed 的独立综合，不把示例目标当成已有成果，也不意味着上游背书。

## Game development vocabulary

Thank you to **Meta Alchemist (@meta_alchemist)** for [95 Essential Game Dev Words Every Vibe Coder Should Know For Better Prompting (Full Guide)](https://x.com/meta_alchemist/status/2132415643630579765). The guide pairs everyday requests with precise game development vocabulary and shows how several techniques can work together. It inspired LoopSeed to ask which combination could change the next decision and what the player should notice.

特别感谢 **Meta Alchemist（@meta_alchemist）**。原文用 95 个游戏开发术语和六组组合示例，把玩家口中的感受与开发者能采取的行动联系起来。受此启发，LoopSeed 加入了对不同原因的比较、可推翻假设的检查，以及对原有体验的保护。

The game polish examples and evaluation protocol are original LoopSeed work. The guide, its prompt collection and its interactive labs are not distributed here. The separate pstack attribution and license above apply to Reframe and Sharpen. No endorsement is implied.

## Pathfinder

Thanks to [liliMozi / Pathfinder](https://github.com/liliMozi/pathfinder) for showing how a worked example can introduce a skill and a small field guide can point to the distinction that matters. LoopSeed applies those ideas to its own playtest and symptom-based reference links.

感谢 [liliMozi 的 Pathfinder](https://github.com/liliMozi/pathfinder) 带来的启发。我们把实机对照放到首页前面，也让智能体能从具体症状找到值得先验证的判断。
