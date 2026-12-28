---
loopseed_version: "0.12.2"
last_updated: "2026-12-28"
update_policy: "required-on-every-version-upgrade"
---

# LoopSeed 使用指南

开放式建议和执行任务都从原始材料里找会改变判断的细节。例如，玩家需要在岔口选路，就沿实际操作顺序检查，做决定时究竟能看见哪些线索。若线索过了岔口才出现，先调整它出现的位置。简单的逐字修改仍直接完成。

默认技能入口接收愿景或具体任务。你可以直接输入一句话，也可以在插件或技能按钮里选择默认示例。

```text
$loopseed 让玩家打完第一局，就想再开一局。
```

> 在授权范围内，把这个作品当作你负责的项目，主动发现并实现最值得追求的体验，让作品的实际表现和使用者的反馈帮助你重新审视任何既有判断，包括我和你自己的判断，并决定下一步往哪里走。

在这个例子里，模型可以改变出牌的节奏，也可以在实际试玩后发现，更值得解决的是结算时玩家无法理解输赢。当前改进做完后，只要授权仍有效，就继续追求愿景。对于 `$loopseed 修好读档后丢失手牌。` 这样的具体任务，确认真实的保存和恢复结果后即交付。

直接说“地宫每条路都一个味儿，LoOpSeEd”即可。即使门、机关和结算全都通过测试，玩家仍可能一路强攻。固定存档和奖励，在两条路上分别试强攻和诱敌，再只改队伍内力，看哪种打法更合算。如果打法已有差异，就检查选门前能否看出来。只要求评审就停在建议，明确的改字任务直接完成。[三组实测](reviews/decision-contrast.md)见记录。参见[跨宿主实测](reviews/natural-calls.md)。

## 经验如何带到下一项任务

先用当前材料找出哪条未知信息会改变决定。比如，两个工具显示同样的文字，选中位置却不同。试一段普通文本和一段含扩展汉字的文本，比较两端实际读写的位置。只有当目标依赖同一种计数规则时，才复用上次的方法。换成排版栏宽，就按新规则测量。

默认只用当前对话。项目已授权维护愿景记录时，把改变判断的条件、做法、实测结果和适用边界简要记在现有 `.loopseed.md` 的正文里。下次先看实际作品，再读这条经验，遇到反例就缩小适用范围或删掉。没有笔记也能工作。启动钩子只提醒，不注入正文。不会自动跨项目搜索、训练模型或修改公共技能。

## 安装与更新

直接将[中文首页的 Agent 安装指令](../README.zh-CN.md#让-agent-安装或更新)交给当前智能体。Codex 可使用仓库 marketplace；其他兼容宿主可按需安装完整技能包。安装阶段只验证技能及宿主能力，不自动启动愿景或信任 Hooks。没有原生技能命令的 Agent 可从 [AGENTS.md](../AGENTS.md) 直接阅读核心技能，在明确委托下工作。对于兼容的项目级加载器，可用首页的离线 setup 工具进行只读安装计划和显式应用；检测到本地改动则停止，不覆盖。安装后的字节一致性不等于宿主已发现技能。

## 种子生长

一句简单的话就是种子。模型先守住其中属于你的感受或想法，再用专业知识和雄心把它放大，最后收拢成一个方向，以及第一处能让人感受到它的改动。其他好点子记在愿景笔记里，不会一起塞进作品。实际使用、真人反馈或停滞带来更大的可能时，再生长一次。具体任务保持原来的大小。

## 愿景循环

方向定下后，模型每轮都从头完整使用作品，找出对愿景最关键的一刻，只做一处改动，再和上一版在相同条件下比较。更好就保留，否则撤回。上一轮留下的待办只供参考，不会自动成为这一轮的目标。

愿景关系到人的感受或行为时，尽早请真人试一次，之后体验改动最多三轮就再试一次。模型会给出一个能直接运行的版本、一件约五分钟的事和一个开放问题，例如“你在哪里觉得没意思了？”。你的回答优先于模型评分和原计划，直接决定下一轮。等待期间，模型继续修缺陷，不在未经确认的体验改动上继续叠加。你自己试也算。

想调整节奏，直接说「每轮都让我试」或「这周不用找我试」。没人能试时，模型会说明体验尚未确认。

## 递归雄心几何与品质认知

`$loopseed 运用递归雄心几何，以核心品质为向心力，在创造中不断发现并实现<愿景>的更高可能性。`

完整探索以核心品质为中心，动态选择十个互补认知维度，每个探索十种雄心可能性，先综合为十条专业 Loop，再跨维度融合为一条综合指令（1 → 10 → 100 → 10 → 1）。这是认知结构，不是十个常驻智能体或一百个任务。明确要求完整探索时遵循规模；资源或有意义的区别不足时如实说明实际规模，普通工作按需选择。

维度是可探索的价值或品质领域，角度是看待这些领域的方法；同一维度可以有多个专家角度，一个角度也可以跨越不同维度。点、线、面、体用于比喻结构性创造：点是创意或假设，线是有依赖或因果关系的实现路径，面是跨路径的协同与冲突，体是经过整合的真实作品。它们不是数学等价，也不是必经流程。优先发现遗漏的维度和有价值的连接，以整体实际表现检验局部改进是否真正产生合力；简单任务无需扩大。

每轮实质性进展后，以真实成果重审方向，保留验证有效的成果，视新证据延续、局部更新或完整重构。既提升作品，也用更强的可检查标杆、专业实践和实际实验修正模型对卓越的理解。用户的品质雄心、模型的暂定判断和实际成果是三件不同的事；不以自评宣称 AAA，也不擅自移动 One-Shotted 已锁定的验收标杆。只请求探索或综合时不自动执行。

[递归雄心几何方法](../skills/loopseed-elevate/SKILL.md#recursive-ambition-geometry-optional) · [品质认知校准](../skills/loopseed/references/quality-methods.md#quality-calibration-for-open-visions)

## 雄心进化：用真实工作发现能力

`$loopseed 在现有授权内，挑战对这个项目的旧能力假设，以可验证的实验发现更值得追求的可能性。`

这不是启动新模式。普通愿景仍由模型自主选择有价值的工作。必要时可用 2x、5x、10x、100x 或工期除以 30 的思想实验反推瓶颈，但不是产量指标、工期承诺或跳过检查的理由。区分真实外部约束、沿用的旧流程与缺失的验证；对无法验证的部分诚实说明，并优先补足值得补足的证据。

例如武侠游戏的背包构筑、江湖探索和战斗机制可以作为相互独立的可玩假设，在可逆的实验环境中与当前版本比较。以真实操作、表现和用户反馈判断，既不把全部实验合并成产品，也不把模型自评当成玩家证据。对长期维护、安全和作品身份仍保持取舍；不值得保留的实验可以撤销，知识留下。

如果某个失败值得以后重试，可利用已有项目知识库或可选的 `IMPOSSIBLE.md` 保存任务、可公开的必要上下文、尝试条件、失败的检查及重新挑战的条件。模型或工具变化不是自动重启授权。回退率、证据到决策的时间和按期淘汰率仅在有真实记录且有助于判断时使用，不强制建立仪表盘。

[雄心进化方法及边界](../skills/loopseed/references/ambition-evolution.md) · [质量验证](../skills/loopseed/references/quality-methods.md)

## 只要建议

`$loopseed 根据当前项目全局，自拟十条专业驱动指令供我选择，随后综合为一条指令。`

只请求建议时不执行。要继续创造，再明确授权 `$loopseed <综合后的愿景>`。[Elevate](../skills/loopseed-elevate/SKILL.md)、Reframe 和 Sharpen 的独立调用始终只给建议。

## 卡住时用的方法

原因或方向不明时，先做最便宜的区分实验，再决定改什么。连续两轮没有进展，就换一种机制，不再微调。[具体做法](../skills/loopseed/references/ambition-evolution.md) · [质量验证](../skills/loopseed/references/quality-methods.md)

### 认知原语与想象力工程

不知道专业词汇，也可以用普通语言描述问题。LoopSeed 从实际作品中识别认知盲区，按需发现专业概念、邻近学科和可验证的突破方向，而不是强制生成一张词汇表。可以明确请求：

```text
$loopseed 帮我发现这个项目目前最值得引入的认知原语，并用一句略带妄想、但可验证的提示词综合它们。只给建议。
```

例如“建筑自由组合”可以通过 Composability（可组合性）、Expressive Range（表达空间）和 Generative Grammar（生成式语法）变成“用更少的房间原语创造十倍有意义的门派形态，同时减少建造操作”。具体的十倍要先定义基线、有效形态与操作负担，再实验验证；不能用随机排列的数量冒充玩法深度。用户没有要求执行时只提供建议；已授权愿景可直接试验并让真实成果修正方向。不要用术语装饰已知答案，不自动扩大普通任务，不修改严格合同。

[发现方法](../skills/loopseed/references/cognitive-primitives.md) · [双语种子库](../skills/loopseed/references/cognitive-primitives-catalog.md)

### 认知演化 · 从一句感受到一次有效的检查

```text
$loopseed 每次打中目标都觉得整个画面顿了一下。给我一句能转给开发的排查建议，先别动代码。
```

建议先看同一次命中前后的出帧间隔、模拟时钟和原本正在走动的路人。如果画面仍稳定刷新，模拟和路人却同时停住，就查暂停指令影响了谁。如果模拟照常推进，画面却隔了很久才刷新，就查这一帧的耗时。只有路人停步还不足以下结论。

同样的思路也能用在软件里。顾客看到两条订单，先核对交易记录，再决定要查重复提交还是重复显示。明确要求只给建议时，回答到此为止。已授权实施时，保留复现条件，做最小改动，比较原有行为和目标体验。

[游戏打磨实例](../skills/loopseed/references/game-polish.md) · [评测记录](reviews/intent-elevation-behavior.md#cognitive-evolution-checks) · [致谢](../ACKNOWLEDGEMENTS.md#game-development-vocabulary)

### 反复出错时，换个做法试一次

直接说「loopseed，又漏了退款，拿上次的流水试一下更稳的核对方法」。保留旧结果，换一种查法，在相同条件下比较退款和正常交易。两种办法各有所长时，再验证组合后的结果。少读几行却漏掉退款，就沿用原办法。对照用本地记录，不能重新发起退款。

只在已有授权和预算内做这件事。值得复用的例外可写回已有项目笔记，下次遇到相似问题先核对条件。只读任务直接在答复里说明。详见[方法对照](../skills/loopseed/references/ambition-evolution.md#test-a-method-change)。

## 持续与恢复

Codex 的原生 Goal 负责跨轮运行。支持 Goal 命令的宿主可以用 `/goal $loopseed <愿景>` 开始。跨会话时，在项目根目录的 `.loopseed.md` 保存愿景、实际观察、开放问题以及授权边界。重开项目后先看作品的现状，再决定从哪里继续。使用者叫停、额度耗尽或需要外部输入时，留下当前进度和原因。宿主关闭期间进度保存在项目里。[状态记录示例](../skills/loopseed/references/state-contract.md#vision)

## 选择严格交付

```text
$loopseed one-shotted 交付可玩的切片，并独立验收它的游玩、存档和重开流程。
```

One-Shotted 适合交付物和验收条件明确的委托。若旧版严格任务仍在进行，按原状态继续。若已结束，后来明确发起的新愿景可引用它的运行编号并独立续跑。以下各节描述严格模式的质量方法、命令和正式验收条件。默认愿景可以按问题挑选其中适用的方法。

## One-Shotted 的质量循环

```text
GOAL：要做什么
  ↓
BAR：什么叫真的好
  ↓
Agent 自己拆解与选择路线
  ↓
真实产物 / 真实运行
  ↓
Fresh Critic 第一手检查
  ↓
Blind / equivalent A-B（适合时）
  ↓
只找一个最大差距
  ↓
修复 → 再运行 → 再比较
  ↓
赢家冻结，输家回滚
```

Runtime Shell 在后台负责：项目上下文恢复、Artifact/Commit Binding、任务所有权、No-idle 调度、哈希证据、独立验证、修复重绑和可恢复状态。

**Shell 不拥有产品质量裁决权。Bar 才拥有。**

## One-Shotted 的四条产品评审规则

### 游戏在运动中判

如果质量声明涉及：

- 动画；
- 镜头运动；
- 战斗阅读性；
- 尺度感；
- 粒子与尘土；
- 输入反馈；
- 节奏；
- game feel；

那么一张漂亮截图不能证明 PASS。

```text
Still win ≠ Motion win
```

必须用录像、实时运行、试玩或其他能够观察运动的证据。

### Critic 必须尽量第一手观察

能力允许时，Fresh Critic 自己：

```text
启动真实 Build
→ 玩 / 操作 / 浏览
→ 自己截图和录片段
→ 自己记录测量
→ 再和 Bar 比
```

Critic 不应把 Builder 挑选的几张“最好看截图”和 Builder 的自我解释当主要证据。

如果 Critic 无法访问 Runtime，必须明确声明限制；此时不能从静态图推断 motion、interaction 或 game feel 已通过。

### 生成资产必须放进产品里判

角色、模型、精灵、特效、动画、材质的独立 Render 可以做 sanity check，但不能单独获得最终的产品质量 PASS。

只要这些因素会影响结果，就必须在真实场景中检查：

```text
真实相机
+ 真实比例
+ 真实灯光
+ 真实 UI
+ 真实动画
+ 真实运行状态
```

**Asset Quality 最终要变成 Asset-in-Product Quality。**

### 每轮主要 Fan-out 后重新整体化

局部都变好，不代表整个产品变好。

每次主要并行改善波次结束后：

```text
合并所有局部赢家
  ↓
Fresh Whole-Product Critic
  ↓
找一个最大的跨模块不一致
  ↓
先修整体一致性
  ↓
再开下一轮大规模 Fan-out
```

局部 Agent 可以分别提高地形、角色、FX、UI，但最终必须重新判断它们是不是还属于**同一个游戏**。

## 新项目：默认先 Goal + Bar，不先采访

如果目标已经清楚，推荐直接关闭创意访谈：

```bash
python <PLUGIN_ROOT>/skills/loopseed/scripts/one_shotted.py init \
  --root . \
  --goal "<goal>" \
  --dialogue off
```

然后声明最少的硬门槛与一个真正可检验的质量 Bar。

```bash
# Hard Floor
python <PLUGIN_ROOT>/skills/loopseed/scripts/one_shotted.py add-gate \
  --root . \
  --id FLOW \
  --title "Complete flow" \
  --criterion "目标构建可以启动并完整走通要求流程" \
  --owner lead \
  --verifier verifier \
  --machine

# Quality Bar
python <PLUGIN_ROOT>/skills/loopseed/scripts/one_shotted.py add-gate \
  --root . \
  --id BAR \
  --title "Inspectable quality bar" \
  --criterion "在等价真实运行证据下，候选达到或击败锁定 Bar，同时不损失产品核心身份" \
  --owner lead \
  --verifier fresh-critic \
  --bar
```

v0.8+ 不允许只有 BUILD/FLOW 等工程 Gate 全绿就写 `VERIFIED`。

## Bar 分三种

### Real Bar｜现实标杆

优先使用现实中可直接比较的：

- 游戏或产品；
- reference frames / clips；
- incumbent build；
- benchmark；
- 可测目标。

### Synthetic Bar｜生成标杆

如果你要做的东西没有有意义的现实世界对应物，不要把 Bar 降级成“高级、AAA、漂亮”。

可以先生成或构造**目标成品应该呈现的可检查表示**，然后冻结为 Synthetic Bar。

例如原创游戏视觉：

```text
用户意图
  ↓
生成目标 Hero View / Gameplay State / Crisis State
  ↓
选定并冻结目标图
  ↓
真实游戏运行截图 / 录像
  ↕
Synthetic Bar
```

关键规则：

- Synthetic Bar 必须先冻结，再用来判断对应候选；
- 不能因为候选打不过就偷偷重生成更容易的 Bar；
- 用户明确改变产品方向时，才重新绑定 Bar；
- 生成视觉 Bar 只能定义视觉目标，不能证明玩法、交互或性能已经成立。

### Hybrid Bar｜混合标杆

不同质量面没有同一个参考时，明确分开：

```text
视觉 → Synthetic / Real visual Bar
运动 → reference clip / runtime Bar
玩法 → scripted playtest Bar
性能 → measured threshold
```

不要揉成一个模糊“总分”。

## 什么是好的游戏 Bar

优先选择 Agent **真的能够检查和比较**的东西：

- 静态视觉：同视角、同分辨率、同状态截图；
- 动态视觉：等价镜头与状态下的 clips；
- 游戏体验：固定输入录像、完整成功/失败/重开流；
- 3D/角色资产：参考 + 目标引擎真实导入 + 场景内比例/灯光/动画检查；
- 性能：FPS、帧时间、内存、加载时间等测量；
- 没有现实补充的原创视觉：冻结的 Synthetic Bar。

```text
工程 PASS ≠ 产品 PASS
视觉 PASS ≠ 行为 PASS
Still PASS ≠ Motion PASS
孤立资产 PASS ≠ 场景内 PASS
能运行 ≠ 成品
```

## Critic 怎么工作

Fresh Critic 看真实产物，不看 Builder 的“我做得很好”。

理想路径：

```text
Critic 启动真实 Build
  ↓
自己玩 / 看 / 操作
  ↓
自己采集 Screenshot + Clip + Measurement
  ↓
和锁定 Bar 做等价比较
  ↓
适合时匿名 X/Y
  ↓
先判赢家，再解释
  ↓
只输出当前最大的一个剩余差距
```

推荐输出：

```text
VERDICT: PASS | FAIL | X_WINS | Y_WINS | INCONCLUSIVE
CONFIDENCE: low | medium | high

EVIDENCE:
- <第一手真实观察 / frame / clip / measurement>

SINGLE BIGGEST GAP:
- <最高价值的一个差距>

BOUNDED REPAIR:
- <一个因果清晰的修复单元>

DO NOT TOUCH:
- <已经通过或不能丢失的部分>
```

适合时反转顺序再判；两次明显冲突就记 `INCONCLUSIVE`，不能平均成假精确分数。

## Ratchet：新版不自动赢

```text
challenger 赢 → 晋级并冻结
challenger 输 → 回滚
证据冲突 → 保留 incumbent，INCONCLUSIVE
硬门槛失败 → FAIL
连续两轮同类修复无进展 → 根因重规划 / STRUCTURAL RESET
```

不要因为“这是新版”“代码更多”“花了更多时间”就给它加分。

## 已有项目：先恢复已定意图

至少检查：

- README / AGENTS.md；
- docs / design / planning / product / spec；
- roadmap / GDD / brief / milestone / decision record；
- 用户最近已明确接受的决定；
- 当前运行产物作为状态证据。

恢复：

```text
哪些决定已经定了
哪些仍然真的开放
哪些资料冲突或过时
当前项目身份是什么
```

恢复的目的是**少问用户问题**，不是多造一个流程。

Context Recovery 与 Creative Dialogue 解耦。即使 `--dialogue off`，已有项目发现规划源时仍先恢复上下文。

## Creative Dialogue 什么时候才开

只有一个条件：

> 存在无法从当前指令或项目权威资料解决、而且会实质改变产品结果的歧义。

这时才使用 `--dialogue on`。

不要问可逆技术细节、仓库已有答案、仅仅因为还没凑满对话轮数的问题。

## Fan-out 什么时候才值得

只有可**独立改进并独立判断**的工作才值得拆出去。

适合：

- 独立资产族；
- 只读调查；
- 独立测试；
- 音频；
- 边界清楚的 UI；
- 性能分析；
- 可独立 A/B 的视觉或特效面。

产品身份、核心循环、共享状态、架构、全局构图/灯光和最终集成保持一个 Lead。

主要 Fan-out wave 结束后必须重新整体化：

> **一个 Fresh Critic 横跨整个产品，先修最大的跨模块不一致，再继续下一波。**

## One-Shotted 的正式验收

```text
CALIBRATE? → BIND → PLAN → IMPLEMENT → VERIFY
                                      ↓ FAIL
                                    REPAIR
                                      ↓
                                    VERIFY
                                      ↓ hard + bar PASS
                                   FINALIZE
```

`VERIFIED` 至少需要：

- 至少一个 required `hard` gate；
- 至少一个 required `bar` gate；
- 所有 required gate 当前绑定证据均 PASS；
- motion claim 在适用时有 motion evidence；
- integrated asset quality 在适用时有 in-product evidence；
- 实现者没有审核自己的 Gate；
- required task 全部 `SUCCEEDED`；
- optional task 显式收口；
- 机器 Gate 真实由 `run-evidence` 执行；
- 视觉/体验 Gate 引用真实哈希产物；
- 修复后重新绑定、重新验证；
- 无开放 P0/P1；
- final report 与当前 run / Gate / evidence / task / binding 一致。

## 诚实停止，不是假装无限循环

Bar 不意味着无限烧预算。

合法结果包括：

- `VERIFIED`：硬地板和 Bar 都有直接证据证明通过；
- `INCONCLUSIVE`：证据不能可靠判定；
- `ROLLBACK`：challenger 输，保留 incumbent；
- `STRUCTURAL_RESET`：局部修补已不合理，换路线；
- `BLOCKED`：存在精确、不可替代的外部阻塞；
- `ABORTED`：用户明确停止。

预算耗尽、Critic 仍然发现明显 Bar 差距、证据缺失，都不能伪装成 PASS。

## 成本纪律

```text
单线程够 → 不并行
一个可检验 Bar 够 → 不造评估委员会
一个 Critic 够 → 不建多层审批
一次可靠 A/B 能回答 → 不先升级 Runtime
治理层没有减少真实不确定性 → 不让它进入主注意力
```

继续保留两条治理原则：

> **No new mechanism without demonstrated product effect.**
>
> 没有证明能让结果更好的机制，不进入核心。

> **Every new control must replace more uncertainty than complexity it introduces.**
>
> 新控制消除的不确定性，必须大于它增加的复杂度。
