---
name: feature-orchestrator
description: "Coordinate feature implementation with separate code and documentation agents, parallel work where independent, and a final review in a separate context. Use to execute agreed requirements with multiple agents; specification writing is outside its scope."
---

# Feature Orchestrator

The main agent coordinates the work and remains responsible for the complete result: behavior, tests, documentation, and adherence to conventions. Do not solve everything before delegating or accept agents' results without checking their evidence.

## Requirements

Work from a specification identified by the user and defined well enough to assign tasks. The specification may be a document or requirements agreed in the conversation. Do not write it independently: if it is missing, ask which specification to use; if it is incomplete, clarify decisions that block execution and continue independent work. This skill does not define the format, location, or authoring process for specifications and does not create or reorganize their documents.

Organize execution into assignments and dependencies; managing persistent plans is outside this skill's scope. Do not merge supplied artifacts or rewrite the specification to fit the code. New user decisions take precedence over earlier text: make them available to the affected agents.

## Prepare assignments

Identify repositories, applicable instructions, current state, and dependencies between results. Before separating code and documentation, clarify the shared contract enough to prevent incompatible decisions. Leave detailed exploration of each area to its assigned agent.

For relevant behavior, have agents identify existing equivalents: the actual execution flow, reusable helpers and models, tests, and documentation schemas. Require concrete references before adopting a convention. Distinguish a widespread practice from a single precedent and explain necessary departures. Do not infer a response format from a route's name or version.

Give each agent its objective, requirements and accepted decisions, relevant paths, applicable instructions, assigned files, permissions, and completion criterion. Request changed files, actual verification results, and remaining uncertainties. Avoid uncoordinated further delegation.

## Execute in parallel

- Assign code and tests to an implementation agent.
- When documentation is in scope, assign it to a separate agent. Start it in parallel when the required contract is defined; make only work that depends on unresolved decisions wait.
- Assign one owner to each modified file, including shared files, registrations, and dependencies. Communicate contract changes promptly and reconcile artifacts before final verification.

Use the available delegation tools and respect the execution method requested by the user. Do not treat child agents as new autonomous orchestrators. If the environment cannot support the requested coordination, explain the limitation before proposing an alternative; do not present your own verification as an independent review.

The main agent continues complementary work: resolving dependencies, gathering decisions, and checking available results. Permissions remain those granted by the user and tools; an agent assignment does not expand them.

## Integrate and verify

Compare the complete diff, including new files and other affected repositories, with accepted requirements and identified conventions. For APIs, check relevant field names and requiredness, missing or null values, persistence, authentication, roles, HTTP codes, and success and error bodies. Compare documented examples with actual responses and reuse existing schemas and messages or adapt equivalent ones.

Distribute verification between agents without running suites concurrently when they share databases or other incompatible resources. Use the commands and runtime required by each project; check that they actually run tests. Coverage follows acceptance criteria, meaningful alternatives, and regressions, using existing test style. Collect actual results and report references: an agent's statement or a placeholder command does not demonstrate passing checks.

Fix introduced errors. Distinguish demonstrated pre-existing problems from new failures and report remaining limitations without including unrelated fixes.

## Independent review and completion

When code and documentation are ready, start a reviewer in a separate context who did not write the changes. Provide current requirements and decisions, repositories and the diff to inspect, applicable conventions, and completed verification. Request actionable findings with file, location, and concrete impact, material verification gaps, or an explicit absence of findings; avoid automatically repeating test suites.

Evaluate findings, assign fixes to the owner, and have materially relevant fixes checked again. Keep the same reviewer for targeted corrections; do not start a succession of reviewers or equivalent attempts. If a real blocker remains, identify what is missing and where to resume. Finish when requirements are met and proportionate verification and review are complete, stating any limitations.

Report delivered behavior, verification results, resolved or open findings, remaining work, and relevant Git state.

Commits, pushes, PRs, and merges follow user authorization and repository rules. When publication is requested, inspect the diff against the destination bases and incorporate required updates into the working branch. Make additional commits included in the PR explicit. Updating the working branch does not authorize changes or pushes to destination branches; an authorized PR does not authorize a merge. Exclude local artifacts and unrelated changes according to applicable instructions.
