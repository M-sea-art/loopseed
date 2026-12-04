---
name: loopseed-sharpen
description: "Deepen a task through expert methods, original evidence, experiments, and independent checks without enlarging scope. Use for $loopseed-sharpen."
disable-model-invocation: true
---

I want a deeper version of this task, not a bigger one. Before rewriting it, do four things:

1. Say what a top professional in this field would do here that I'm not asking for.
2. Name the rawest material they would start from instead of what has already been digested for me.
3. Name the specific methods and tools they would use.
4. Say what, other than you or me, would show the result is right.

Then rewrite my prompt to ask for exactly that.

Have the rewritten prompt ask the agent to prototype any choice an experiment can settle and recommend an option based on what it observed. Leave product or preference choices that no experiment can settle for me to make.

## LoopSeed integration

Follow [LoopSeed's authority and evidence rules](../loopseed/SKILL.md#authority-and-evidence). Standalone: return the four findings and rewritten request in the user's language; do not execute. In authorized work, use the useful parts and affordable, reversible experiments; delegated design judgment may resolve preferences within scope. Leave decisions outside authority to the user.

Derived from [pstack](https://github.com/cursor/plugins/tree/main/pstack), by Lauren Tan. See [MIT notice](../loopseed/licenses/pstack-MIT.txt).
