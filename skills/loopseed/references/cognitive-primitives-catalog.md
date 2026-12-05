# Cognitive Primitives — starter catalog / 认知原语种子库

A bilingual index for [the discovery method](cognitive-primitives.md). Each row is a compact seed: meaning, recognizable trigger, an ambitious direction and a check or limitation. These are introductory working definitions and original candidate challenges, not implementation prescriptions, performance results or proof. The cross-domain uses are hypotheses until checked in a real project. Verify specialized applications and citations with Reframe when needed. Use only the few that change the current decision; this catalog is deliberately not exhaustive.

The first twelve terms from the owner's discussion of Poteto's vocabulary post are included across the first three groups. Additional seeds extend that discussion into modular design, verification and systems thinking. English terms support search; Chinese glosses support learning.

## Game feel and play / 游戏手感与玩法

| Concept / 概念 | Meaning | Recognize it when | Ambitious direction | Evidence / boundary |
|---|---|---|---|---|
| Coyote Time / 郊狼时间 | Permit a jump briefly after leaving support. | Players narrowly miss a platform jump. | Explore forgiveness without eliminating timing skill. | Replay near-edge inputs; reject unintended double jumps. |
| Input Buffering / 输入缓冲 | Retain an early input until the next valid action window. | Fast sequences drop intended actions. | Accept intentional near-misses without accidental actions. | Compare input logs, action timing and erroneous queued actions. |
| Hitstop / 命中停顿 | Briefly freeze relevant motion at impact. | Hits feel weightless. | Differentiate weapon weight through timing, without sluggish control. | Compare motion captures and input responsiveness; distinguish it from knockback. |
| Impact Frame / 冲击帧 | Use a deliberately striking visual frame at the impact beat. | Hit moments are hard to perceive. | Make decisive hits readable with minimal visual noise. | Frame-by-frame comparison; check flash accessibility and readability. |
| Anticipation / 动作预备 | Prepare a movement with a readable preceding action. | Attacks feel sudden or unearned. | Communicate intent before contact without making combat lethargic. | Observe tell recognition and reaction windows in real play. |
| Game Juice / 游戏反馈增益 | Coordinated audiovisual and motion feedback amplifies actions. | Correct actions feel unrewarding. | Make simple interactions satisfying without hiding useful information. | A/B actual interaction; remove feedback to test its contribution. |
| Meaningful Choice / 有意义的选择 | Alternatives differ in consequences that matter to the player. | Many options collapse to one dominant strategy. | Make fewer choices support more distinct viable strategies. | Compare actual decisions and tradeoffs; cosmetic differences do not count. |
| Emergence / 涌现 | Interactions among simpler rules produce higher-level behavior. | Every event needs a bespoke script. | Discover unscripted, legible stories from interacting rules. | Trace causal histories; uncontrolled randomness is not meaningful emergence. |

## Interaction and product / 交互与产品

| Concept / 概念 | Meaning | Recognize it when | Ambitious direction | Evidence / boundary |
|---|---|---|---|---|
| Perceived Latency / 感知延迟 | The delay users experience, which can differ from processing time. | Clicks feel unresponsive. | Make the system acknowledge intent immediately while preserving truthful status. | Measure input-to-feedback and completion separately; observe users. |
| Optimistic UI / 乐观式界面 | Show a provisional result before confirmation, then reconcile. | Network round trips interrupt simple actions. | Make reversible operations feel immediate even on slow links. | Inject rejection, conflict and out-of-order responses; never falsely confirm irreversible actions. |
| Graceful Degradation / 优雅降级 | Retain essential behavior when some capabilities fail. | Weak hardware or missing services break the whole experience. | Preserve core work under degraded conditions. | Disable dependencies and capabilities; check the promised essential functions. |
| Progressive Disclosure / 渐进式披露 | Reveal secondary complexity when it becomes relevant. | The first screen overwhelms newcomers. | Keep expert depth while shrinking initial decision burden. | Measure first-task success and expert discoverability. |
| Information Scent / 信息气味 | Cues help a person predict what a link or action will reveal. | People repeatedly open the wrong panel. | Make next actions self-explanatory before clicking. | Observe wrong turns and destination prediction. |
| Affordance / 可供性 | Action possibilities arise from the relationship between an actor and an object. | Users cannot tell what is manipulable. | Make interaction possibilities legible through appropriate signifiers. | Observe unprompted discovery and accessibility; visual cues alone are signifiers. |
| Cognitive Load / 认知负荷 | Mental effort demanded by a task and its presentation. | Routine actions require remembering too many rules. | Reduce avoidable mental effort without flattening meaningful depth. | Compare errors, completion and reported effort; fewer controls alone prove little. |
| Time to Value / 价值到达时间 | Elapsed time until a user obtains a meaningful benefit. | Onboarding delays the reason to use a product. | Deliver the first real benefit earlier without fake progress. | Define the user-valued event and compare actual time to reach it. |

## Engineering, concurrency and logic / 工程、并发与逻辑

| Concept / 概念 | Meaning | Recognize it when | Ambitious direction | Evidence / boundary |
|---|---|---|---|---|
| Liveness / 活性 | A desired eventual event occurs under stated assumptions. | Accepted work can wait indefinitely. | Make eligible work eventually advance under specified fairness and resource assumptions. | Analyze progress properties; finite tests expose failures but do not prove unbounded eventuality. |
| Deadlock Freedom / 无死锁性 | No reachable execution stalls through mutually blocking dependencies within the model. | Workers hold resources while waiting on one another. | Eliminate circular resource waits without sacrificing necessary consistency. | Inspect ownership graphs and adversarial schedules; absence of deadlock does not guarantee fairness. |
| Linearizability / 可线性化 | Concurrent operations behave like a legal sequential history that respects real-time precedence. | Concurrent actions double-spend a resource or observe impossible state. | Make shared inventory operations appear atomic to callers. | Check invocation/response histories against a sequential specification; not just final totals. |
| Vacuous Truth / 空真 | A universal statement holds if its domain has no members satisfying a counterexample. | All tests pass because nothing was actually exercised. | Make verification reject irrelevant empty workloads where nonemptiness is part of the claim. | Assert meaningful witnesses or coverage separately; empty-domain truth is not a logical error. |
| Invariant / 不变量 | A property preserved by every allowed state transition. | Fixes move bugs between flows. | Discover critical invariants and try to break them across legal transitions. | Generate adversarial sequences; formal claims need a model and proof. |
| Property-based Testing / 基于属性的测试 | Generate inputs to test stated general properties rather than only handpicked examples. | Edge cases recur despite example tests. | Turn recurring failure classes into properties with shrinking counterexamples. | Check nontrivial generators and failures; generated tests are not exhaustive proof. |
| Idempotency / 幂等性 | Repeating an operation has the same intended effect as applying it once. | Retries duplicate orders or changes. | Make retries safe under interruption. | Replay identical requests, interruptions and relevant conflicts; respect operation identity. |
| Resource Reservation / 资源预留 | Reserve capacity or inputs for a future action under explicit ownership rules. | Tasks compete for the same scarce slot. | Prevent duplicated allocations and release abandoned reservations. | Stress cancellation, expiry and concurrent acquisition; avoid starvation. |

## Generative systems and cross-domain / 生成系统与跨学科

| Concept / 概念 | Meaning | Recognize it when | Ambitious direction | Evidence / boundary |
|---|---|---|---|---|
| Composability / 可组合性 | Compatible parts can be assembled into useful larger wholes. | Each new room or feature requires bespoke integration. | Use a smaller set of interoperable primitives to expand meaningful outcomes. | Compare valid combinations, integration costs and regression behavior. |
| Orthogonality / 正交性 | Design dimensions can vary independently to the degree intended. | Changing a room's appearance accidentally changes its behavior. | Separate independent dimensions while preserving deliberate interactions. | Vary each dimension independently; verify intended coupling remains. |
| Generative Grammar / 生成式语法 | A vocabulary and production rules generate valid structures. | Every map or layout is hand-authored. | Generate diverse valid spaces from a compact set of rules. | Sample valid and invalid outputs; check topology, reachability and design identity. |
| Expressive Range / 表达空间 | The kinds and distribution of outputs a generator can express. | A generator makes many superficially different layouts. | Expand meaningful variety rather than raw permutation count. | Define domain-specific descriptors; measure coverage, bias and holes. |
| Combinatorial Depth / 组合深度 | Interactions among choices produce strategically distinct consequences. | Content grows but play remains repetitive. | Find more viable strategies from fewer elements. | Compare strategies and outcomes; raw combination counts are not depth. |
| Self-Organization / 自组织 | Global patterns arise from local interactions without a single central planner directing each step. | NPC groups feel centrally scripted. | Explore local behavior rules that produce coherent routines. | Trace local decisions and emergent patterns; watch for instability. |
| Feedback Loop / 反馈回路 | A system's output affects later inputs or behavior. | Progress stalls or runaway advantages dominate. | Design reinforcing and balancing responses that create sustainable tension. | Measure causal effects over time; check delays and runaway behavior. |
| Adjacent Possible / 邻近可能性 | Newly available capabilities make previously inaccessible next possibilities reachable. | A breakthrough does not change the roadmap. | Let verified progress expose new opportunities rather than repeat a fixed plan. | Name the actual new capability and demonstrate a newly feasible next step. |

## Selected source anchors / 部分已核对的参考入口

These sources illustrate particular terms; they are not evidence that every suggested challenge works, nor a complete bibliography.

- Celeste's published [Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) and [Classic.cs](https://github.com/NoelFB/Celeste/blob/master/Source/PICO-8/Classic.cs) show jump grace and input buffering in implementation; do not copy timing constants blindly.
- Nielsen Norman Group, [Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/), discusses disclosure and information scent.
- MDN, [Graceful degradation](https://developer.mozilla.org/en-US/docs/Glossary/Graceful_degradation), describes preserving essential web functionality when advanced capabilities are unavailable.
- Herlihy and Wing, [Linearizability: a correctness condition for concurrent objects](https://doi.org/10.1145/78969.78972), 1990, is the original formal reference; use the exact history model for proof.
- Smith and Whitehead, [Analyzing the Expressive Range of a Level Generator](https://dblp.org/rec/conf/fdg/0001W10.html), 2010, studies generated-content variety and evaluation. See the [workshop abstract](https://www.pcgworkshop.com/database.php) for the scope of the method.

For the originating pstack integration and attribution, see the [bundled MIT notice](../licenses/pstack-MIT.txt). The catalog's explanations, example ambitions and checks are LoopSeed's synthesis.
