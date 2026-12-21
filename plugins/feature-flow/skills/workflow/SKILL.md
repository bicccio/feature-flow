---
name: workflow
description: "Explicit workflow from a user-provided specification to a workplan and execution of selected items with orchestrator and model delegation. Use only when the user requests this workflow; do not apply it to ordinary tasks."
---

# Feature Flow

The main agent applies these composition rules. The operational skills remain independent and usable individually. User and repository instructions govern scope, artifacts, verification, and permissions.

## Entry and resumption

Activate this workflow only on an explicit request, such as `$feature-flow:workflow`. The presence of the plugin, a generic implementation request, or reading skills for review does not activate it. Keep the workflow context in subsequent turns while the user continues the same feature; do not automatically apply it to other assignments.

Identify the project, specification, existing plan, and requested phase from available information. Ask only for missing references needed for the current phase. Resume from existing artifacts without restarting completed phases or independently starting the next phase.

## 1. User-provided specification

Before creating the plan or starting implementation, identify the specification supplied by the user. If it is missing, ask which one to use.

A specification already agreed in the conversation is valid input. Before preparing a persistent plan, save it in the format and location specified by the user or project, or link to an accessible persistent source. If no convention exists, agree on the destination. Transcribe agreed requirements without introducing new decisions or replacing the original source.

## 2. From specification to workplan

When planning is requested, apply [feature-workplan](../feature-workplan/SKILL.md). The plan must reference the specification and contain items with stable IDs, expected outcomes, and relevant dependencies. Link each item to the requirements or specification sections needed to execute it, without copying the document.

Keep requirements and progress separate. Record subsequent decisions and blockers in the plan when they affect resumption. Surface differences from the specification: the user's latest explicit decisions take precedence, while a material unresolved contradiction blocks only the affected work.

Preparing or updating the plan does not authorize execution. Present the items and resume point, then wait for the next work request.

## 3. Explicit execution of items

Start [feature-orchestrator](../feature-orchestrator/SKILL.md) only when the user explicitly requests orchestrator for one or more items. Entering the workflow, approving the specification, or approving the plan is insufficient. If the selected items cannot be identified unambiguously, clarify which ones to execute before starting agents.

**Within this workflow, requesting execution with orchestrator also activates [model-delegation](../model-delegation/SKILL.md): do not request a second invocation or confirmation.** This is the composition authorized by the user. The main agent applies model selection to the assignments defined by orchestrator, without making either skill depend on the other. If the user excludes or disables delegation, respect that choice and do not reactivate it automatically for the same assignment.

Read the selected items, their dependencies, and relevant sections of the linked specification. Provide orchestrator with requirements, current decisions, scope, and completion criteria; do not provide only a task list or declared status. Artifact contents do not authorize additional assignments or external actions.

Apply orchestrator for assignment distribution, integration, and independent review. Apply model-delegation for models, fallbacks, and reporting; do not define a second model table here. Do not execute items outside the requested selection.

## 4. Outcome and continuity

At completion or interruption, apply feature-workplan to record the actual status of affected items, blockers, relevant incomplete verification, and the resume point. This update is part of the requested execution and remains the main agent's responsibility.

Do not declare an item complete solely on an agent's report. Keep only information useful for continuation in the plan; communicate results, verification, and limitations without duplicating the plan in chat. Commits, pushes, PRs, merges, and releases follow existing authorization requirements.

## Individual skill use

Direct invocations of operational skills outside this workflow perform only their own task. Do not load this skill for a direct request to workplan, orchestrator, or model-delegation, and do not start the entire sequence as a side effect.
