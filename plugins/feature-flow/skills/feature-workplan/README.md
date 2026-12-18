# Feature Workplan

Feature Workplan is an Agent Skill for continuing software feature work across sessions. It keeps a minimal local workplan with the intended outcome, work items, and the point from which to resume.

Code and tests remain the primary documentation of the implementation. The workplan preserves what a new session cannot recover from the repository: requested outcomes, agreed exclusions, non-obvious decision rationale, blockers, and unfinished work. It does not require a detailed plan or repeat what the code already explains.

## When to use it

Use this skill when a feature:

- has several independently discussable or executable parts;
- will continue across multiple agent sessions;
- includes dependencies, migrations, cleanup, rollout, or rollback;
- needs accepted decisions and unresolved questions kept separate.

It does not create a plan for a small one-session coding task or a general product roadmap. Small changes still include maintaining any existing plan they affect.

## What it does

The skill:

- creates or updates `.agent-workplans/<feature-id-or-slug>.md` by default;
- records the objective, item status, decisions and blockers needed for remaining work, and where to resume;
- divides the feature into stable work items such as `WP-01`, `WP-02`, and `WP-03`;
- lets a new session resume one item by reading the workplan and checking the current code and tests;
- uses a short list by default, adding dependencies, acceptance criteria, risks, or rollout notes only when they affect continuation;
- makes plan cleanup part of task completion, updates affected text in place and minimizes retained text and planning context;
- preserves discussion-only requests without changing files;
- works with a single agent and uses delegation only when the host supports it and the task materially benefits.

## Quick start

You need Node.js, npm, and an agent that supports Agent Skills.

From your project directory, install the skill:

```bash
npx skills add bicccio/feature-workplan
```

Then ask your agent:

```text
Use the feature-workplan skill to create a minimal workplan so this feature can continue across sessions.
Use audit-logging as the feature slug. Do not modify application code.
```

The agent should create:

```text
.agent-workplans/audit-logging.md
```

It should also report where to resume, material unresolved human decisions, and whether the artifact is tracked, ignored, or merely untracked.

### Keep workplans private or share them deliberately

The skill checks the artifact's Git status but does not change your ignore rules. To keep workplans local, add this entry to your project's `.gitignore`:

```gitignore
.agent-workplans/
```

If the workplan is useful to the whole team, review its contents and track it deliberately instead. Workplans can contain project decisions and implementation details.

## Continue the work later

Use the artifact as the starting point in a new session, then inspect the current code and tests to confirm the recorded state. An interrupted item should identify what remains unfinished and any pending verification needed to continue.

Discuss one item without changing files:

```text
Use the feature-workplan skill. Read .agent-workplans/audit-logging.md and discuss WP-03 only. Do not modify files.
```

Execute one item and update its recorded status:

```text
Use the feature-workplan skill. Implement WP-03 from .agent-workplans/audit-logging.md, run proportionate verification, and update the workplan.
```

Record a decision made during discussion:

```text
Use the feature-workplan skill to record this decision in .agent-workplans/audit-logging.md: audit writes will be asynchronous and retried.
```

Discussion and diagnosis requests do not authorize file changes. An explicit implementation request allows the selected work item, its normal verification, and progress updates to the workplan.

## Installation options

Install for the current project:

```bash
npx skills add bicccio/feature-workplan
```

Install globally for your user:

```bash
npx skills add bicccio/feature-workplan --global
```

Select agents non-interactively:

```bash
npx skills add bicccio/feature-workplan --agent codex claude-code cursor opencode pi
```

The installer detects available agents and lets you choose whether to copy or symlink the skill.

## Verify the installation

List installed project or global skills:

```bash
npx skills list
npx skills list --global
```

Confirm that `feature-workplan` appears, then use the quick-start prompt above. Successful runtime verification creates the workplan without modifying application code.

## Update

```bash
npx skills update feature-workplan
npx skills update feature-workplan --global
```

## Remove

```bash
npx skills remove feature-workplan
npx skills remove feature-workplan --global
```

## Manual installation

If Node.js and npm are unavailable, create the user-level directory for your agent and copy `SKILL.md` and `LICENSE` into it:

| Agent | Directory |
|---|---|
| Codex | `~/.codex/skills/feature-workplan/` |
| Claude Code | `~/.claude/skills/feature-workplan/` |
| Cursor | `~/.agents/skills/feature-workplan/` |
| OpenCode | `~/.agents/skills/feature-workplan/` |
| Pi | `~/.agents/skills/feature-workplan/` |

The installed directory must contain `SKILL.md`. Delete that directory to remove a manual installation. Consult your agent's current documentation if its configured skill roots differ from these defaults.

## Compatibility

The repository contains one standard `SKILL.md` with no required scripts, dependencies, subagents, or platform-specific metadata.

Installation layout, listing, removal, remote project installation, and remote updating were verified with Skills CLI 1.5.25 on 2026-09-11.

| Agent | Tested version | Runtime status |
|---|---:|---|
| Codex | 0.154.0 | Discovery, planning-only creation, and cross-session resumption verified in headless mode with the standard sandbox. |
| Claude Code | — | Installation layout verified; runtime not tested. |
| Cursor | — | Installation layout verified; runtime not tested. |
| OpenCode | 1.18.30 | Explicit loading, planning-only creation, and cross-session resumption verified headlessly with the free `muse-spark-1.3-contributor-free` model and direct-execution prompts. Behavior remains model-dependent. |
| Pi | 0.84.4 | Explicit loading, planning-only creation, and cross-session resumption verified headlessly. |

These results describe the tested versions and environments; they are not minimum-version guarantees.

Compatibility reports are welcome. Include the agent and version, installation method, prompt, observed result, and whether any files other than the workplan changed.

## License

[MIT](LICENSE)
