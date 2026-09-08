# pstack models

Optionally copy this file to `~/.config/pstack/models.md`. Replace `inherit` with model names accepted by your environment. No configuration is required.

For a single-helper role (`fastest`, `strongest`, `swarm workers`), a comma-separated list gives alternatives in preference order. Use the first available name. Missing roles or exhausted alternatives use the current model. `inherit` means the current model; `swarm workers` can also refer to `fastest` or `strongest`.

Panel roles (`arena runners`, `interrogate reviewers`) use one helper per entry, including repeated entries. An unavailable entry falls back to the current model and is reported as a substitution. With no panel line, use four current-model helpers, subject to available concurrency. A one-entry line requests one helper.

`arena cross-judge pool` supplies one judge, not a panel. Prefer an available model from a different family than the author; otherwise take the first available entry, then the current model. Report when independent model families are unavailable.

```
fastest: inherit
strongest: inherit
arena runners: inherit, inherit, inherit, inherit
arena cross-judge pool: inherit
interrogate reviewers: inherit, inherit, inherit, inherit
swarm workers: fastest
```

Roles:

- `fastest` is where trivial mechanical edits go.
- `strongest` is where prose, judgment, and the hardest code go.
- `arena runners` build the competing candidates in the arena skill. Prefer different model families.
- `arena cross-judge pool` supplies the arena's one judge. The skill prefers a family different from the parent's.
- `interrogate reviewers` staff the interrogate review panel.
- `swarm workers` is the default swarm worker model. The value `fastest` or `strongest` refers to those roles.

Architect uses the arena roles. How and why use fastest for investigators and strongest for synthesis. Reflect uses strongest for its three lenses and synthesis, preferring different available families for the lenses. Feature work chooses fastest or strongest by difficulty. A task's explicit model choices override this file.
