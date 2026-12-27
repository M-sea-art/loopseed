<div align="center">

<img src="assets/loopseed.svg" width="100%" alt="LoopSeed" />

**English · [简体中文](README.zh-CN.md) · [Playtest](#one-prompt-two-voyages) · [Usage](#choosing-an-invocation) · [Install](#install-or-update-with-your-agent) · [Agent guide](AGENTS.md)**

</div>

# LoopSeed

**Give your agent a vision. Let each iteration reveal what’s worth building next.**

LoopSeed gives coding agents the skills to pursue a long-term vision. Describe the experience you want to create without having to plan every step. Within the scope you authorize, the agent tries the product, finds where a change could matter most, and draws on expertise across disciplines to build and test a solution.

**Each iteration can also change what the agent aims for.** The agent uses real results and feedback to question both your assumptions and its own. It keeps what works and can change course to pursue a possibility neither of you saw at the start.

```text
$loopseed Make players want to play again after their first round.
```

## One prompt, two voyages

Two fresh Codex sessions started with the same diving game and the same prompt (translated above from Chinese). In the original, bringing a catch home changed little about the next voyage.

| Player moment | LoopSeed v0.8.1 | LoopSeed v0.9.0 |
|---|---|---|
| Collect four pieces of glass | Bank the catch to see lamp progress and a best score. | The return button tells you exactly which lamp you can light before you bank. |
| Sail again | Check the tide forecast and follow the only route. | Pick a safe first dive at White Sand Bay or try for 5–8 pieces at Green Conch Reef with a 1-in-4 chance of hitting a current on the first dive. |

![Two browser runs from the first dive through banking and choosing the next voyage](docs/reviews/v0.9.0-playtest/first-voyages.gif)

[Download the original and both playable builds (ZIP)](docs/reviews/v0.9.0-playtest/playable-builds.zip) · [Read the test method and limitations](docs/reviews/v0.9.0-playtest/README.md)

One run per version, with the same replay seed and first-dive inputs. The recording shows a new decision. Whether people actually want to play again remains an open question.

## Choosing an invocation

Try `loopseed fix the double payout` or `这段太硬了，LoOpSeEd`. Use the name anywhere, in any case. A bare `loopseed` continues a clear authorized task. The agent chooses a method and checks the result. Advice stays advice. Quotes and mentions do not start work. If your host requires explicit selection, use `$loopseed` or its skill picker.

| What you want | Example | When work ends |
|---|---|---|
| A continuing project vision | `$loopseed Make the first round worth playing again.` | The agent chooses subsequent improvements within the authorization. An owner stop, exhausted allowance or genuine external blocker ends the run. |
| A bounded change | `$loopseed Fix the hand disappearing after a saved game is loaded.` | The agent delivers after checking that the hand survives a real save and reload. |
| Formal acceptance of a deliverable | `$loopseed one-shotted Deliver a playable slice with verified save, reload and restart.` | The strict runtime issues a receipt once every required hard floor and quality bar has a recorded pass from its assigned verifier, bound to the exact candidate. [What the receipt proves](#what-a-verified-receipt-proves) |

`$loopseed` can also return advice: ask it to discover professional directions, let you choose, or synthesize an ambition. No execution follows advice alone.

## Install or update with your agent

Copy this instruction into your coding agent. Install for the current project unless you request user-wide installation.

```text
Install or update LoopSeed from https://github.com/M-sea-art/loopseed (main).
Read AGENTS.md, the core skill, and the relevant installation code/configuration.
Choose the supported installation method for this host and project.
Keep all four skill directories intact and adjacent; do not flatten them.
Preserve existing user configuration and local changes. Do not approve hooks,
start a Goal, modify the target product or launch an autonomous loop as part
of installation. Verify discovery of loopseed, loopseed-elevate,
loopseed-reframe and loopseed-sharpen, and report the installed source commit,
paths and any unsupported capabilities. Installation alone is not execution
authorization.
```

<details>
<summary>Manual installation, updates and compatibility</summary>

### Codex plugin (supported local marketplace)

In a terminal with a recent Codex CLI:

```sh
codex plugin marketplace add M-sea-art/loopseed --ref main
codex plugin marketplace list
```

Then open the Codex plugin browser (`/plugins` where available), or the local marketplace in the ChatGPT desktop plugin directory, select **LoopSeed** and install. Review bundled hooks separately if the host offers them. Start a new session and confirm the skill is discoverable. For updates, use `codex plugin marketplace upgrade loopseed` and refresh/reinstall the installed plugin if necessary; verify the new content rather than assuming a refresh succeeded. This repository marketplace is not a public-directory listing.

Windows hooks try Python 3 via `python`, `python3`, then `py -3`. If neither hook starts, check `Get-Command python,python3,py -All` in the host environment and verify a real interpreter runs. A Store alias alone is insufficient.

### Skill-only installation (other compatible agents)

Clone the full source from main, inspect the installation path, and use the host's skill installation mechanism. For a compatible project-local loader, the optional offline setup tool can plan and verify the complete copy without manually merging four directories:

```sh
python tools/loopseed_setup.py --project "/path/to/project" --skills-dir .agents/skills
python tools/loopseed_setup.py --project "/path/to/project" --skills-dir .agents/skills --apply
```

Use the actual project-relative loader directory, e.g. `.claude/skills`. The first command is read-only. The second requires installation authorization; it refuses conflicting or locally modified trees, leaves other skills alone, and records content hashes in a local setup receipt for safe updates. Repeat with a newer trusted checkout to update. It never activates hooks, a Goal or production. Verify actual host discovery separately. For conflicts or an interrupted setup, inspect the reported paths; do not blindly delete the receipt or recovery files.

 For manual setup, copy the four complete, sibling directories under `skills/` into the host's project skills directory (Codex: `.agents/skills/`; Claude Code: `.claude/skills/`). Keep the checkout as a source for documentation and licenses. Preserve existing files; update only the installed LoopSeed directories after checking local changes. On hosts without a skill loader, explicitly read the core skill and its referenced files instead; do not claim installation.

Skill-only setup does not install plugin lifecycle hooks, and native Goal, subagents, tools and shell access depend on the host. For strict delivery, use the bundled Python CLI with the actual checkout/plugin root in place of `<PLUGIN_ROOT>`; Git and Python 3.11 are the tested prerequisites. See [installation conventions](https://developers.openai.com/api/reference/cli) and [Codex marketplace documentation](https://developers.openai.com/plugins/build/plugins).

</details>

## Start here for agents

Check [discovery, selection and behavior](docs/reviews/natural-calls.md) separately. Existing strict runs without a matching session stay quiet until an [authorized handoff](skills/loopseed/references/state-contract.md#session-ownership).

[AGENTS.md](AGENTS.md) is the short host-neutral entry: identify intent, read the core skill, and load deeper methods only as needed. No native command or installation is required to read and apply the skill with explicit user authorization. A read-only state command in the entry also makes existing project recovery available without native hooks.

## Find a method by symptom

| What you hear | First check |
|---|---|
| “Every fork plays the same.” | [Generative systems](skills/loopseed/references/cognitive-primitives-catalog.md#generative-systems-and-cross-domain--生成系统与跨学科) · Hold the party and map constant. Does the best tactic change between routes? |
| “Players can't find the return button.” | [Interaction design](skills/loopseed/references/cognitive-primitives-catalog.md#interaction-and-product--交互与产品) · Did they notice the button? What did they expect it to do? |
| “Retrying paid out twice.” | [Engineering](skills/loopseed/references/cognitive-primitives-catalog.md#engineering-concurrency-and-logic--工程并发与逻辑) · Trace one request ID to the ledger. Did it produce two writes or two notifications? |

## Cognitive Evolution

> “Players say skipping the reward animation makes them luckier.”

A developer could spend a day tuning the drop table. A cheaper first step is to replay the same save twice, changing only whether the reveal is skipped. Compare the grant, the inventory and the next draw.

| What changed? | Where to look |
| --- | --- |
| Two callbacks for one claim | Check whether the inventory actually changed twice. |
| Same grant, different next draw | Trace which random stream the animation consumed. |
| Same events and inventory | Check what the player saw and could verify after skipping. |

One replay can expose a different result. A claim about better odds needs many matched opportunities. That distinction changes the experiment.

LoopSeed combines [Cognitive Primitives](skills/loopseed/references/cognitive-primitives.md) when they change a decision. The [bilingual starter catalog](skills/loopseed/references/cognitive-primitives-catalog.md) and [game polish examples](skills/loopseed/references/game-polish.md) load on demand. Clear tasks stay small. Insights from one project need testing in another before they become general guidance. [Read the agent comparisons and limitations](docs/reviews/intent-elevation-behavior.md#cognitive-evolution-checks).

```text
$loopseed Players lose interest at the first fork. Give me one experiment to learn why. Advice only.
```

Thanks to **[Meta Alchemist (@meta_alchemist)](https://x.com/meta_alchemist/status/2132415643630579765)** for the 95-term game development guide that inspired this work. [Credits and origins](ACKNOWLEDGEMENTS.md#game-development-vocabulary)

### When the same mistake returns

LoopSeed can [test a change to its own approach](skills/loopseed/references/ambition-evolution.md#test-a-method-change). Suppose reading one section saves time on a misplaced character but misses a freeze during the same action. Replay both cases before keeping the shortcut. An existing project note can carry the exception forward. This adapts [Harness²](https://github.com/google-research/harness2) without adding a service or a required step.

For repeatable local checks, the optional [Python helper](skills/loopseed/scripts/loopseed_probe.py) replays the baseline, retests earlier combinations and splits a failed shortcut. It writes only with explicit opt-in. [Ten replay tasks](docs/reviews/method-replay.md) show both gains and regressions.

When individual edits stall, the [host model](skills/loopseed/references/ambition-evolution.md#host-proposals) can propose combinations and revise them after a local trial. Keep the simpler method if it wins. [Historical developer tasks](docs/reviews/host-replay.md) include a case where ordinary replay did better.

## Continuing in Codex

A running Codex Goal can carry a vision across turns. On a surface with the Goal command, start it directly with `/goal $loopseed <vision>`. When a session needs a handoff, the agent keeps the vision, latest observed change and open question in the project's `.loopseed.md`. Reopening the project provides that context for a fresh look at the actual work. A stop request or exhausted allowance takes priority. [State and recovery](skills/loopseed/references/state-contract.md#vision)

## Quality and delivery

When an actual question calls for a reference, a fresh critic or a blind comparison, the agent can use that method. Choosing One-Shotted explicitly brings in its full delivery protocol, including first-hand evidence for the running product, commit and artifact binding, recovery, and checks assigned to a verifier other than the implementation owner. Existing active One-Shotted runs follow their recorded protocol. [Quality methods](skills/loopseed/references/quality-methods.md) · [One-Shotted guide](skills/loopseed/references/one-shotted-mode.md)

### What a VERIFIED receipt proves

- **It proves** that each required gate has a recorded pass for the same commit and artifact. For a command gate, the recorded command ran and exited with code zero. For a human or visual gate, the evidence file exists and its hash is stored.
- **It does not prove** that the check was a good test of the written criterion. A script that only prints `verified` also exits with code zero. Verifier names are declared by whoever runs the CLI. They must differ from the implementation owner, but nothing authenticates who is behind them.

Before relying on a receipt, read the recorded commands and evidence, and confirm that each check fails on a version you know is broken.

<details>
<summary>Explore vision prompts, elevation and autonomous selection</summary>

> Within the authority you have been given, take responsibility for this project. Discover and realize the experience most worth pursuing. Let the work itself and the people who use it change your mind about any design judgment, including yours and the user's, and decide where to go next.

## One entry point, optional expertise

The core selects the intent and acts within authority; [Elevation](skills/loopseed-elevate/SKILL.md) discovers better directions using [Reframe](skills/loopseed-reframe/SKILL.md), [Sharpen](skills/loopseed-sharpen/SKILL.md) and creative divergence as needed. The existing standalone commands (`$loopseed-elevate`, `$loopseed-reframe`, `$loopseed-sharpen`) remain advice-only. No additional engine. [Attribution](ACKNOWLEDGEMENTS.md#pstack)

For a deeper creative search, try `$loopseed Use recursive ambition geometry to pursue <vision>.` [Recursive Ambition Geometry](skills/loopseed-elevate/SKILL.md#recursive-ambition-geometry-optional) explores complementary quality dimensions through expert angles, connects ideas into coherent paths and integrated outcomes, and revisits one synthesized direction after meaningful progress. The full requested 10×10 exploration is optional for ordinary work; actual evidence improves the agent's quality judgment, not just the artifact. It adds no second execution loop.

## Intrinsic ambition by default

An authorized vision already carries the ambition to challenge limits, simplify, seek hidden failures, reconsider the design and raise the quality standard. You do not need to keep asking for 100× improvement, unlimited-time thinking or world-class results. The agent chooses the strongest useful, verifiable opportunity and improves its way of working as it goes. Methods stay on demand; a bounded task remains bounded. This is an ambition, not a guarantee of a numerical gain, universal host support or unattended execution without authorization.

[Ambition Evolution](skills/loopseed/references/ambition-evolution.md) helps an agent challenge inherited estimates, discover bottlenecks, and test larger or structurally different possibilities when useful. Expand only as far as meaningful verification and the actual allowance permit. Treat disposable experiments as learning, not permanent commitments; preserve reusable evidence of failures and revisit it when relevant conditions change. These are optional methods inside the same vision loop, not another command or acceptance protocol.

## Autonomous creative selection

An authorized vision delegates routine decisions to the agent. When the next action is clear, it acts. When the direction is uncertain, it discovers materially different mechanisms, chooses the smallest useful experiments, compares real outcomes and integrates a winner or retires a failed route without waiting for a menu selection. [Adaptive exploration and selection](skills/loopseed/references/ambition-evolution.md#adaptive-exploration-and-selection) connects Cognitive Primitives, Elevation, native independent workers (when available), the existing quality Ratchet and learning from outcomes. It can preserve distinct valuable alternatives as knowledge without turning them into competing goals or maintained features. It does not install a swarm runtime, create new state, change permissions or bypass strict acceptance.

</details>

## More detail

- [Side-by-side game trial and playable builds](docs/reviews/v0.9.0-playtest/README.md)
- [Production usage guide — 中文](docs/usage-guide.zh-CN.md)
- [One-Shotted mode](skills/loopseed/references/one-shotted-mode.md)
- [Autonomy after lock](skills/loopseed/references/autonomy-after-lock.md)
- [State contracts](skills/loopseed/references/state-contract.md)
- [Runtime ladder](skills/loopseed/references/runtime-ladder.md)
- [Acknowledgements](ACKNOWLEDGEMENTS.md)

<details>
<summary>Local checks for maintainers</summary>

## Validate locally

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

MIT. See [LICENSE](LICENSE).
