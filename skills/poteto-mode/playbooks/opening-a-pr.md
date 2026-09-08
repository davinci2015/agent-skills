### Opening a PR

Invoked at the end of every other playbook.

**Workspace.** Work in the workspace you were started in, on a change off `trunk()`, per the **jj** skill. Never create, forget, or delete a workspace, and never touch another one (`<name>@` in `jj log`). Subagents share your working copy, so serialize code-writing helpers or hand each a scratch directory outside the repository. Unrelated dirty work is just another change, so `jj new 'trunk()'` and keep going. Snarled state: `jj new 'trunk()'` and redo minimally. The old changes stay reachable in `jj log` and `jj op log`.

**Changes.** Describe and `jj new` liberally. Before opening PRs, shape history into small ordered changes with `jj split` and `jj squash`. Each change is a future PR: landable, ordered to tell the story. `jj squash --into` the change a fix belongs to. New change when separable. Never rewrite a change already pushed on a bookmark someone else reviews or builds on. Fix forward instead: `jj new <bookmark>`, edit, `jj describe`, `jj bookmark move <bookmark> --to @`, `jj git push --bookmark <bookmark>`.

**PRs.** Run `/deslop` from `cursor-team-kit` over the diff before commit. Run `/no-comments` before review. Write every PR title, PR description, and commit body with `/technical-writing`, then apply `/unslop`. Apply every technical-writing layer except Diátaxis. Use one word for each action, keep articles, and avoid `-ing` when a plain verb works.

**Titles.** Use Conventional Commits in the form `type(scope): subject`. Use `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, or `perf` as the type. Use the changed area, such as `pstack` or `poteto-mode`, as the scope. Keep the subject short and imperative. Name a real symbol when one carries the change. For example, `fix(pstack): retarget opening-a-pr babysit trigger`. Do not add a trailing period.

**Descriptions.** The PR body is a briefing, not the lab notebook. A reviewer who has the diff should learn why the change exists, what is out of scope, and how you proved the change works. The squash-merge body is the PR body. If the body would make the squash-merge longer than about 40 lines, cut the body.

Use these sections in order. Drop a section when it has nothing to say.

- `## Why`. State the intent and approach in one or two short paragraphs. Do not list change ids or rebase genealogy. Do not add a "based on trunk" preamble.
- `## Scope`. Use bullets to list real symbols and paths. Name both sides of a rename or retarget. State what is in and out only when the boundary matters. Do not write a file-by-file essay.
- `## Tradeoffs`. Name only rejected alternatives that a reviewer would otherwise ask about. Skip this section when there was no real choice.
- `## Blast Radius`. In one to three sentences, name who or what the change touches and why the change is safe or risky. State the continuing cost if trunk stays red without the fix.
- `## Verification`. Name each real run path and its outcome. For a performance change, report one primary number with its unit in `before → after` form. Link the arena or swarm directory for the remaining evidence. Do not include sample-size methodology, swarm recitals, or metric tables.

After these sections, attach videos or screenshots when they prove a claim. Do not paste commit ids, swarm or arena lane recitals, lever-correction essays, file-by-file checklists, or "CLEAN" verdicts. Put these details in a linked artifact. Do not use `## Summary` or `## Test plan` boilerplate. A commit body does not restate its subject.

**Forge.** GitHub through `gh`. A PR is a pushed bookmark: `jj bookmark create <name> -r <change>`, `jj git push --bookmark <name>`, then `gh pr create --head <name> --base <base>`. Never let `gh` infer the branch, since jj leaves git HEAD detached: `--head` on create, an explicit PR number on commands that target one PR. In a workspace without a `.git` directory add `--repo <owner>/<repo>` (from `jj git remote list`) too.

**Size and stacks.** Prefer five narrow PRs to one large PR. A stack is a chain of changes with a bookmark at each PR boundary. The root PR targets trunk. Each child sits on its parent's exact tip and its PR targets the parent bookmark: `gh pr create --head <child> --base <parent>`. Retarget an existing child with `gh pr edit <pr> --base <parent>`. Start from trunk only for independent work. Before substantial stack work, `jj git fetch` and `jj rebase -s <root change> -d 'trunk()'`, then push the stack's bookmarks with `jj git push -r 'trunk()..<tip bookmark>'`, never `--all`. Change ids survive the rebase, commit ids do not.

**Readiness.** Open every PR ready, never as a draft. Omit `--draft`. Cloud-agent PR tools default to draft, so set `draft: false` on every PR creation call. If a PR still opens as a draft, run `gh pr ready <number>`. Run `gh pr view <number>` before you refer to PR status.

**Babysit.** Opening a PR does not start a babysit. Post the URL and keep building. Finish the phase or stack first. Run a separate babysit pass only when the user asks for one after the whole stack exists. A babysit for each new PR stalls the build and spends checks on commits that later waves restart. Push back when feedback drifts from intent.

A subagent that opens a PR runs `interrogate`, `/deslop`, and `/no-comments`. It returns the URL and does not babysit. Return to the parent.
