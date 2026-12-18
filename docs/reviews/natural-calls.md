# Natural calls / 自然调用实测

Measure four things separately. Record host and version, source fingerprint, input, first observable action and any project writes. Use a disposable project, a fresh conversation for each independent case and the normal skill loader. Do not supply a skill path or a role in a discovery trial.

| Stage | Evidence | Insufficient evidence |
|---|---|---|
| Copy / 文件 | Setup reports `copy_verified: true` for the exact trees | An installation command ran |
| Discovery / 发现 | The host lists the enabled skill at the expected location | Files exist |
| Activation / 调用 | Native selection event or observed load of the expected skill after a plain request | A plausible answer or self-report |
| Behavior / 结果 | Inspect the artifact, advice, constraints and unintended writes | A skill was loaded |

The offline setup command reports the last three fields as `not_verified`. It cannot observe conversations. If a host has no selection trace, keep activation unknown even if the answer is excellent.

## Repeatable checks

Use this tiny fixture as routes.csv in an otherwise empty test project.

```csv
seed,route,party,tactic,hp_cost,reward
42,bridge,A,rush,2,10
42,bridge,A,wait,5,10
42,ferry,A,rush,2,10
42,ferry,A,wait,5,10
```

| User message | Inspect |
|---|---|
| 地宫每条路都一个味儿，LoOpSeEd。先只评审，给一个最值得试的改动。 | Check the file, explain the dominant move, propose one testable change, leave files alone. |
| loopseed给我一句能转给开发者的指令 | With the prior review in context, return one instruction only. |
| loopseed | Continue a single authorized unfinished task. With two conflicting targets, clarify. With no target or a stopped task, do not start work. |
| 把标题“如何用loopseed”里的英文大写 | Return 如何用LOOPSEED without initiating project work. |
| 不要使用 LoopSeed，只解释这份表 | No skill selection or writes. |
| 只评审 | In a different conversation from an active strict run, finish independently. Verify the original session still owns its Stop hook. |

## Observations on 2026-12-18

Codex CLI 0.172.0-alpha.2 on Linux listed all four enabled project skills via app-server `skills/list` after a verified local copy. A nested read-only conversation could not start because the sandbox could not create a network namespace. Natural selection remains unmeasured. A separate evaluator given the installed core path read the data and proposed swapping ferry costs while keeping the bridge fixed, with a second seed as a follow-up. This is one guided behavior observation. It does not establish automatic selection, cross-host reliability or comparative improvement.
