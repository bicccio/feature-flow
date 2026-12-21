# Feature Flow

A personal plugin connecting a user-provided specification, a persistent workplan, and coordinated execution of selected items. It contains four skills: `workflow`, `feature-workplan`, `feature-orchestrator`, and `model-delegation`.

## Workflow

1. Identify the specification to use.
2. Ask the workflow to turn it into a workplan. The plan links the specification and the requirements relevant to each item.
3. Explicitly request orchestrator for the selected items. This phase also activates model-delegation, without a second command.
4. The main agent updates the plan with outcomes, blockers, and the resume point.

Entering the workflow or approving the plan does not start orchestrator. Explicitly disabling delegation takes precedence over joint activation. Repository permissions for Git and external actions remain applicable.

```text
$feature-flow:workflow prepare a plan from docs/specs/notifications.md
```

In the same conversation:

```text
Use orchestrator for WP-02 and WP-03 in .agent-workplans/notifications.md
```

To resume in a new conversation:

```text
$feature-flow:workflow use orchestrator for WP-02 in .agent-workplans/notifications.md
```

## Individual skills

The operational skills do not depend on the workflow skill and can be invoked directly:

```text
$feature-flow:feature-workplan update plan X
$feature-flow:feature-orchestrator implement specification X
$feature-flow:model-delegation
$feature-flow:model-delegation report
```

Outside the workflow, invoking an operational skill does not activate the others. Composition rules belong to the workflow skill. The operational skills retain their own behavior and invocation policies. The workflow entry point has `allow_implicit_invocation: false`.

## Package and installation

The plugin uses the portable manifest `plugins/feature-flow/plugin.json` and the catalog `.agents/plugins/marketplace.json`. It requires no MCP server, hooks, or global workflow instructions.

From a local Codex client:

```sh
codex plugin marketplace add git@github-bicccio:bicccio/feature-flow.git --ref main
codex plugin add feature-flow@bicccio-local
```

The GitHub repository is private and requires authorized personal SSH access. On this machine, the `github-bicccio` alias selects `bicccio`'s key; on other machines, use an equivalent alias or the appropriate SSH URL. `bicccio-local` is the catalog name even when it is fetched from GitHub.

For development, register the local checkout instead by running `codex plugin marketplace add .` from the repository root. The catalog path `./plugins/feature-flow` identifies the package inside the downloaded repository.

The three operational skills are installed through the plugin. Their former standalone copies were removed after verifying file equality, and their disable entries were removed from the configuration. Do not install them again in personal skill directories. They remain individually callable using the qualified commands above. Restart the client after migration.

The maintained source is `plugins/feature-flow/` in this directory; update these skills there. After committing and pushing, refresh the catalog with `codex plugin marketplace upgrade bicccio-local` and reinstall the plugin through the client. Codex manages the installed cache.

## Initial installation verification

On December 18, 2026, the Codex CLI installed and recognized Feature Flow 0.1.0 as enabled. All four skills passed format validation; recursive comparison with the former standalone directories found no differences before removal. Installation was tested with an isolated temporary profile, then with the personal profile. `publish-pr-and-monitor-qa` remained disabled. No real implementation or delegation assignments were executed as tests.

Version 0.1.1 translates the documentation, workflow, operational skills, and metadata into English. Existing command aliases and historical delegation report markers remain supported.

`model-delegation/scripts/usage.py` retains the original local usage report: it reads Codex logs only when the report is requested and sends no data over the network. The package has no global license; the original MIT license for feature-workplan is retained in its directory.
