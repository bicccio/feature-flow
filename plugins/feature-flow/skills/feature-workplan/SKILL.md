---
name: feature-workplan
description: Keep software feature work resumable across sessions with a minimal local workplan. Use when asked to preserve work items and decisions, resume unfinished work, or change something covered by an existing plan, even in a small task. Do not create a plan for a simple one-session coding task or a general product roadmap.
license: MIT
---

# Feature Workplan

Keep software work resumable across sessions with one concise Markdown artifact. Code and tests remain the primary documentation of the implementation; the workplan preserves intent and continuity that the repository does not already explain. Follow repository instructions first.

Plan cleanliness is a primary requirement and part of task completion. Before finishing any task that changes a planned item or records an authorized decision, reconcile the affected text with the actual outcome, replace superseded notes, and remove duplication and details no longer needed to resume. Keep this maintenance local to the affected content.

Before recording a detail, ask whether the next session needs it and whether it can already be recovered from the repository. Keep requested outcomes, agreed exclusions, non-obvious decision rationale, blockers, and the point from which to resume. Do not duplicate implementation descriptions, code structure, or behavior already clear from code and tests.

## Locate the artifact

- Use the path supplied by the user when present.
- Otherwise reuse the relevant existing document. Do not create another plan or companion summary for a routine update.
- When a new document is needed, use `.agent-workplans/<feature-id-or-slug>.md` in the repository root.
- Derive a stable lowercase filename from a feature ID or short slug. Ask only when no safe identifier can be inferred.
- Treat the artifact as personal/local by default. Check whether Git tracks or ignores it and report the result; do not edit ignore rules or commit the artifact unless explicitly requested.

## Create or refresh a workplan

When asked to create or update a workplan:

1. Synthesize the conclusions already established in the conversation. Inspect relevant repository code and tests when needed to ground file locations and dependencies.
2. Preserve confirmed decisions and rationale that cannot be recovered from the repository and still affect remaining work. Mark material missing information as open instead of inventing it.
   When a decision depends on information, evidence, feedback, or external conditions that are not yet available, determine whether it blocks the current work or only a later step. Continue independent work when safe, recording any working assumption as provisional rather than accepted, together with the point at which confirmation becomes necessary.
3. Split work into items that can be meaningfully discussed or completed in separate sessions. Do not create separate items for every component or routine implementation step.
4. Order items by dependency and give each a stable ID such as `WP-01`. Do not renumber existing items during later updates.
5. Create or update the artifact without changing application code. Preserve useful existing content and user edits.

Use the smallest document that lets a new session identify the intended result and resume work without the original chat. A short list is usually sufficient. Keep:

- the feature identifier and objective, including agreed exclusions when needed;
- work items with stable IDs, intended outcomes, and factual status;
- decisions, provisional assumptions, and unresolved blockers needed for remaining work;
- the next item or action to resume, including what remains unfinished for an interrupted item.

Add dependencies, file references, acceptance criteria, verification notes, risks, or migration and rollout instructions only when they change how a later session should proceed. Do not require a summary table, a section per item, timestamps, a decision log, or empty headings. Keep each fact in one place: link to existing documentation instead of rewriting it. An index should locate documents without duplicating their status, decisions or release state.

Suggested statuses are `proposed`, `ready`, `in-progress`, `blocked`, and `done`. Prefer factual status over optimistic status.

Keep file maintenance terse. Update the current state in place and remove stale notes or details that implementation has made recoverable from code and tests. A completed item usually needs only its outcome and status; retain rationale only if losing it could cause a later session to reverse an intentional choice. Remove completed entries when they no longer help continuation; do not maintain a catalogue already supplied by Git or project documentation. Do not create backup copies, archives or snapshots during routine updates, or append session summaries, routine activity logs, repeated context or verbose verification output.

After writing, briefly report the changed path, where to resume and material unresolved decisions. Mention tracking status when new, changed or relevant to privacy. Do not reproduce the plan in chat.

## Work on one item

When asked to discuss or execute an item:

1. Read the workplan to identify the selected item's intended outcome, dependencies, accepted decisions, and resume point.
2. Check the item's recorded state against current code, tests, and verification evidence. A recorded status alone does not establish completion.
3. Stay within that item. Surface newly discovered cross-item impact, but do not implement adjacent items without explicit scope.
4. Respect the requested mode: discussion or diagnosis does not authorize file changes; an implementation request includes normal in-scope edits, validation, and progress updates to the workplan.
5. When updates are authorized, record only changes needed for continuity: item status, remaining work, material decisions or blockers, and the next action. For an interrupted item, include pending or failed verification if it affects resumption. Remove notes now explained by the implementation. Correct any known index or summary references made false by the change, preferably replacing duplicate state with a link. Do not scan unrelated plans.

If the selected item is blocked by a material unresolved decision, ask only the minimum question needed to proceed; record the blocker when workplan updates are authorized.

## Close a work session

Before ending an authorized work session, leave the affected workplan with a factual current status and a clear resume point, even after a small implementation change. Record failed or pending verification only when it affects the next session. Keep the plan about continuity; it does not prescribe implementation, delegation, model selection, or review procedures.
