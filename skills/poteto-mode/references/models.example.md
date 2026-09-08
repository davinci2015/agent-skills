# pstack models

Copy this file to `~/.config/pstack/models.md` and edit it. Every pstack skill that spawns a helper reads it.

One line per role: the role name, a colon, then a comma-separated list of model names as your agent tool spells them. A skill uses the first name in the list that it can actually spawn, so you can list names for several tools on one line. Panel roles run one helper per entry, so the list length sets the panel size. The word `inherit` means run on your own model. A role with no line behaves as `inherit`.

```
fastest: haiku, fast
strongest: fable, opus, deep
arena runners: fable, opus, sonnet, fable
arena cross-judge pool: opus, fable
interrogate reviewers: fable, opus, sonnet, fable
swarm workers: fastest
```

Roles:

- `fastest` is where trivial mechanical edits go.
- `strongest` is where prose, judgment, and the hardest code go.
- `arena runners` build the competing candidates in the arena skill. Prefer different model families.
- `arena cross-judge pool` supplies the arena's one judge. The skill prefers a family different from the parent's.
- `interrogate reviewers` staff the interrogate review panel.
- `swarm workers` is the default swarm worker model. The value `fastest` or `strongest` refers to those roles.
