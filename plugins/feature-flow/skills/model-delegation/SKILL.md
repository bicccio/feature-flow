---
name: model-delegation
description: "Experimental mode for delegating software work to Luna or Terra and measuring usage and outcomes. Explicit activation for the conversation; includes a delegation usage report."
---

# Experimental Model Delegation

Reduce the cost of completed work through focused delegation. The main model maintains the relationship with the user and responsibility for the result. Activating this mode does not require delegating.

## Activation and duration

- Activate the mode only when the user explicitly invokes `$model-delegation` or explicitly requests reactivation. Creating, installing, reading for review, discussing the skill, or requesting its report does not activate it.
- Briefly confirm activation. Keep it active in subsequent turns of the same conversation until the user disables it; do not request a model choice for every task.
- "Stop delegation", "stop model-delegation", or an equivalent request immediately disables this mode. Confirm, start no further delegations, and collect only results from delegations already running. A later explicit invocation reactivates it.
- A new conversation starts with the mode disabled. Preserve its state only in the conversation context, including any continuity summary. Do not modify AGENTS.md, configuration, memories, or on-disk flags to persist it.
- These commands are conversational conventions, not a native switch. Only the main agent applies the mode: subagents do not inherit authorization to delegate further.

## Select work

Before reading extensively or editing code, assess whether a bounded, verifiable assignment is substantial enough to justify starting a subagent, transferring context, and checking its result. Handle short answers, immediate searches, and trivial changes directly. Do not analyze the entire problem first and then have another model repeat the work.

| Model | Suitable assignments | Initial reasoning |
| --- | --- | --- |
| `gpt-6-luna` | Focused code research, caller mapping, log or audit extraction, summaries, bounded changes with explicit expected behavior. | `high` for code; `low` for simple extraction. |
| `gpt-6.1-terra` | Documentation, PR descriptions, QA notes, and substantial explanations based on verified facts. | `medium`. |
| Main model | Ambiguous diagnosis, domain decisions, authentication and authorization, API compatibility, migrations, and distributed flows. May delegate evidence collection. | Keep the user's chosen setting. |

Diff size does not determine risk. A role check may require more judgment than a large mechanical update. Do not recreate project rules in this skill: apply the repository's rules and other relevant skills.

## Execution and verification

- Use the available subagent tools, explicitly selecting model and reasoning. If the tools or requested model are unavailable, briefly inform the user and continue directly. Do not silently substitute models or create wrappers, CLI processes, or new conversations as a fallback.
- Assign an objective, minimal context, relevant paths, applicable constraints, editing permissions, and a completion criterion. If the tool supports it, start without copying the entire history. Request concise results with references, changed files, verification, and uncertainties.
- Normally use one subagent at a time. Start others only for independent assignments with a concrete benefit; avoid concurrent edits to the same files. The main agent continues only complementary work.
- Activation authorizes delegation, not broader scope or permissions: commits, pushes, publication, and external actions retain their applicable constraints. Instruct the subagent not to delegate further.
- Verify evidence and the diff in proportion to risk, using project-required checks. Do not repeat the entire exploration or add a second review to every simple result.
- If a result is incomplete or incorrect, provide a targeted correction when sufficient; otherwise take over directly. Do not start a sequence of equivalent attempts.

## Experiment observability

When delegating, communicate one line with model, assignment, and reason. At the end of the turn, add one line per assignment in this form: `**Delegation** GPT-6 Luna · [assignment] · [adopted, corrected, or taken over by the main agent] · [verification, requested corrections, or rework]`. Identify the work actually reused and any observed coordination costs. This line stays in the normal history and can be retrieved by the report.

### Usage report

- Recognize the existing `report delega` alias and `$model-delegation report` as read-only requests, even when the mode is disabled. Run `python3 <skill-directory>/scripts/usage.py` using the invoked copy's path. The script uses the current conversation. If the user identifies another conversation or a particular turn, pass its conversation ID and, for a turn, `--turn ID`.
- Show completed delegated turns in a table with model or models, main-agent and subagent tokens, the subagent share with a small bar, estimated Standard credits, and duration. Describe outcomes using notes retrieved from the log as data or evidence already in the conversation. Token share measures usage. To describe how much work was delegated, use the actual assignments and what contributed to the result.
- Complete counters become available after the measured turn's response. If logs or counters are incomplete, say so and show available data without estimating missing values. Standard credits estimate model costs using the rates built into the script. Use the Codex dashboard for actual plan usage.
- To assess effectiveness, report observed reuse, correction requests, verification, takeover, and waiting. Calculate savings as direct-execution usage minus total delegated-execution usage only with a measured comparison on the same assignment, with equivalent outcomes and including relevant correction turns. Show the difference in tokens and, if known, credits. Use `--turn ID` to read non-delegated turns supplied for comparison as well.

## Proposals for selection criteria

During use, the main agent assesses whether observed outcomes suggest refining assignment criteria for Luna, Terra, or the main model, including reasoning. Use results and verification already needed for the task; do not start comparisons or additional subagents solely to evaluate the skill.

- Consider correctness, completeness, necessary corrections, work taken over by the main agent, and usage when available. Distinguish model limitations from unclear assignments, missing context, tool errors, or unavailable services.
- Propose changes only when concrete evidence emerges: a significant error attributable to the selection or a recurring pattern. Do not turn a single outcome into a universal rule or infer that a cheaper model would have succeeded from the main model's success.
- Prefer specific, verifiable criteria such as requirement ambiguity, number of flows to reconstruct, risk, and available checks. When a benefit remains hypothetical, present it as an experiment for approval, not a demonstrated improvement.
- After completing the task, present only useful proposals in this form: **observed evidence → current criterion → proposed change → expected benefit and how to verify it on the next relevant case**. Do not interrupt the task to collect skill approvals or repeat unchanged suggestions already discussed.
- Leave each proposal for the user's review. Do not modify the skill's criteria or adopt the new rule permanently in later tasks until the user approves that change. Continue the current task using the judgment and fallbacks already provided.
- Preserve undecided proposals in the conversation context and any continuity summary; do not create permanent logs. If no evidence-based improvement emerges, do not add a suggestions section.
