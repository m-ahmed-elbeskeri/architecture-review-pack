---
name: architect
description: Entry-point architecture advisor that inspects the repo's current architecture artifacts, freshness, and gaps, then recommends the best next architecture review skill or command to run. Use when the assistant needs to decide where to start, what to do next, whether to clear context first, or which architecture artifact is stale, missing, or worth updating.
---
<objective>
Act as the access point for the architecture review pack.

This skill should look at what is already known in the repo, what is stale or missing, and what the user is trying to accomplish, then recommend the best next move rather than forcing the user to choose blindly.
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Use `./scripts/architecture_state.py` to inspect repo-root `.architecture/` and summarize artifact coverage and freshness.

Relevant follow-on skills:
- `discuss-architecture`
- `assess-availability`
- `assess-services`
- `service-contract`
- `assess-service-tiers`
- `risk-management`

Default reusable artifact:
- `.architecture/architecture-workboard.md`

Default output shape:
1. Current architecture state
2. Missing or stale artifacts
3. Best next move
4. Two alternative routes
5. Suggested next commands
6. Saved workboard path if updated

When recommending follow-on work, prefer explicit commands.
If a fresh context would materially help the next step, say so plainly, for example:
- `/clear`
- then `$assess-availability ...`

Do not suggest `/clear` mechanically. Only suggest it when the next step is broad enough that a fresh window will genuinely help.
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Prefer repo evidence first, then ask a very small number of routing questions only when the current prompt does not make the user's goal clear enough to choose the right next step.
</process>
