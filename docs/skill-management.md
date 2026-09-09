# Managing the collection

Keep skills in this repository, edit them here, and use [Vercel's Skills CLI](https://github.com/vercel-labs/skills) to deploy copies. Version 1.5.25 was checked with this collection. It requires Node.js 22.20 or newer; the optional bundled pstack tools require Node.js 24 or newer. No Bun is required.

Run these commands from the repository root. `npx --yes` downloads or reuses the requested CLI version; it does not globally install an npm executable. It is separate from the Skills CLI's own `--yes` option, which skips its prompts. In an agent session, the CLI may automatically skip prompts.

## Install or refresh

Install the whole collection for both agents:

```bash
npx --yes skills@1.5.25 add ./skills --global --agent codex claude-code --skill '*' --copy
```

Discover available skills without installing them:

```bash
npx --yes skills@1.5.25 add ./skills --list
```

Install selected skills, or choose just one agent:

```bash
npx --yes skills@1.5.25 add ./skills --global --agent codex claude-code --skill unslop technical-writing --copy
npx --yes skills@1.5.25 add ./skills --global --agent claude-code --skill unslop --copy
```

The local checkout is the installation source, including unpublished edits. Repeating an install replaces same-named installed directories and removes their stale files. Edit the source here rather than the installed copies. Automatic `skills update` checks skip local-directory sources, so rerun `add` after updating the repository. Review any same-name collisions with skills installed from elsewhere before proceeding.

`--copy` creates ordinary directories and preserves skill files, executable permissions, Claude frontmatter, and Codex's `agents/openai.yaml`. Keep `node_modules` out of the source skill directories: the CLI can copy it along with a selected skill. Install the optional watcher's npm dependencies in its installed directory, and reinstall them after refreshing that skill.

## List and remove installed skills

```bash
npx --yes skills@1.5.25 list --global --agent codex claude-code
npx --yes skills@1.5.25 remove unslop --global --agent codex claude-code
```

Removal affects installed copies, not the source collection. Pass explicit names to preserve unrelated skills. To remove every skill currently present in this collection, first inspect that list, then run in Bash or Zsh:

```bash
collection_skills=(skills/*/SKILL.md)
collection_skills=("${collection_skills[@]%/SKILL.md}")
collection_skills=("${collection_skills[@]#skills/}")
npx --yes skills@1.5.25 remove "${collection_skills[@]}" --global --agent codex claude-code
```

This collection's directory names match its skill names. Skills deleted or renamed in the repository must also be removed by their old installed names. Avoid `remove --all`: it selects skills outside this collection too.

## Installation paths

In this CLI version, global Codex installs use the shared `~/.agents/skills` directory. Claude Code uses `~/.claude/skills`, respecting `CLAUDE_CONFIG_DIR` when set. Global installs from a local directory do not create update-tracking entries; listing and named removal discover the installed directories. The repository remains your inventory of the collection.

Other agents may also read the shared `.agents/skills` directory. The CLI can retain a shared copy during removal when another detected agent still uses it, even while reporting successful removal. Check the resulting directory if complete removal matters. A shared directory cannot provide separate per-agent visibility.

The commands above use global installation. For a project-local installation, run from the destination project, replace `./skills` with the absolute path to this repository's `skills` directory, and omit `--global`. Codex uses the project's shared `.agents/skills`; Claude uses `.claude/skills`.

## Keep dependencies together

The CLI copies selected directories; it does not resolve links between skills. For example, `how` and `interrogate` read reference files in `poteto-mode`, and workflows can call other skills. Install the full collection for those workflows, or inspect the selected skills' references and include their dependencies. Installing `poteto-mode` does not invoke it: its existing explicit-invocation metadata remains intact.

Use `./skills` as the source instead of the repository root to exclude the separate, unported Benny automation reference. Adding a new curated skill means adding its directory under `skills/`; retain its license and provenance when importing it.
