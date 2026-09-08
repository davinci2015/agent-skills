# Set up pstack

In this page you install the skills, optionally name the models pstack uses, and run your first task.

## Install the skills

Clone this repository and run the installer from its root:

```bash
bin/pstack-install install --agent codex
bin/pstack-install install --agent claude
```

It copies every skill under `skills/` into the selected agent's directory. Codex uses `~/.agents/skills` (override with `PSTACK_CODEX_SKILLS_DIR`), Claude uses `${CLAUDE_CONFIG_DIR:-~/.claude}/skills`, and Cursor uses `~/.cursor/skills`. Choose one with `--agent codex`, `--agent claude`, or `--agent cursor`; omitting the option targets all three. It refuses to overwrite a skill that already exists unless you pass `--force`, which also replaces a same-named custom skill. `status` shows what is installed, `uninstall` removes the current pstack names, and `--dry-run` previews any command. Use the same agent selection for those commands. Re-run the installer with `--force` after pulling a new version. It only knows the skill names in the current checkout; a removed skill from an older installation must be removed separately. Unrelated skills are preserved. Copies exclude `node_modules`; the optional `watch-pr` helper needs its npm dependencies installed separately.

## Name your models, or don't

Every helper pstack spawns is chosen by role: your fastest model for mechanical edits, your strongest for prose, judgment, and hard code, and panels of reviewers for the review skills. With no configuration, each role runs on the model you are already using.

To change that, copy [`models.example.md`](../../skills/poteto-mode/references/models.example.md) to `~/.config/pstack/models.md` and edit the roles you care about. Single-helper roles use a comma-separated list of alternatives, taking the first available model. Panel roles run one helper per entry, with unavailable entries replaced by the current model and reported. Missing panels use four current-model attempts. `inherit` means the current model. The example file defines all roles and fallback rules.

## Prove app behavior, or don't yet

pstack verifies by driving the real surface. If your project has no way to do that, [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) writes a project-local `verify-<app>` skill that teaches agents to use your app the way a user does, and proves it works once before handing it over. [Verify and ship](./06-verify-and-ship.md#create-a-project-verification-skill) covers when it earns its place.

## Run your first task

Codex detects installed skills automatically; if they do not appear on the next turn, restart Codex. Start a new Claude Code session to load its copies. In Codex, invoke a skill with `$poteto-mode`; in Claude Code, use `/poteto-mode`. Pick something real but small, and describe it the way you'd describe it to a colleague:

```text
/poteto-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

Watch the todo list. Its first items are the matched playbook's steps copied in, the Feature playbook for this prompt. If `/poteto-mode` skips a step, the step stays in the list with `skip: <reason>`, so you can see what it chose not to do.

From here you can type normal follow-ups. `/poteto-mode` is sticky. It stays on for the conversation until you opt out by saying so.

Next: [Route work through `/poteto-mode`](./02-poteto-mode.md).
