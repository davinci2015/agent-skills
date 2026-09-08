---
name: jj
description: Version-control rules. A repository with a .jj directory is a Jujutsu (jj) repository and git is never run in it. Load before any change, rebase, push, PR, or history operation, and whenever you would have reached for a git command.
---

# jj

A repository with a `.jj` directory (look in the working directory and its ancestors) is a jj repository. Use jj there and never git, even when a `.git` directory is present alongside. Fall back to git only when no `.jj` directory exists. You know jj. For syntax, use `jj help <command>`, `jj help -k revsets`, and `jj help -k templates` rather than guessing. Quote every revset argument in the shell: `'trunk()'`, not `trunk()`. This file holds only the rules that apply here and the places where jj behaves differently from what a git habit expects.

## Rules

- **Workspaces belong to the user.** They created them by hand and decide what runs where. Work in the workspace you were started in. Never run `jj workspace add` or `jj workspace forget`, never delete a workspace directory, and never touch another workspace's `<name>@` change or the files under its directory.
- **Other workspaces may sit on top of your changes.** Before any rewrite (`rebase`, `squash`, `abandon`, `describe` on an ancestor), run `jj log -r '(<change>::) & working_copies() ~ @'`. If it prints anything, another workspace's working copy descends from that change and the rewrite would rewrite their work. Stop and report instead.
- **The operation log is shared by every workspace.** Before `jj undo`, inspect `jj op log` and ensure the operation is yours and no other workspace has advanced since it. If ownership or concurrent activity is uncertain, fix forward. `jj op restore` also restores repository-wide state; it is not a lane-local alternative.
- **Parallel writers share your working copy.** Serialize code-writing helpers, or give each a scratch directory outside the repository. A full second checkout, when truly needed, is a scratch clone under `/tmp`, never a workspace. Pin its starting commit and give it the current input files, including unpublished changes. Have it return a diff from that baseline plus any binary files. Review and apply the intended edits in your assigned workspace, then verify there. A scratch clone does not need a remote push to hand work back.
- **Cite change ids for identity, commit ids for exact content.** A change id survives rebases and edits. A verdict, verification, or review applies to a commit id, and a rebase voids it even though the change id is unchanged. Compare two states of a change with `jj interdiff --from <old commit> --to <new commit>`; empty output means nothing changed.
- **Never rewrite a change someone else has pulled or is reviewing.** Fix forward: `jj new <bookmark>`, edit, `jj describe`, then `jj bookmark move <bookmark> --to @` and `jj git push --bookmark <bookmark>`. Without the move the bookmark and the PR stay where they were. Rewriting your own unreviewed work is normal.
- **Push only what you mean.** `jj git push --bookmark <name>` or `-r <revset>`. Never `--all`; other workspaces' bookmarks live in the same repository.
- **Describe every change before it becomes a PR.** The canonical order for a bug fix is the failing test as its own change, then the fix.
- **Never let `gh` infer the branch.** jj leaves git HEAD detached even in a colocated repository. Pass `--head <bookmark>` on `gh pr create` and an explicit PR number on commands that target one PR. In a workspace without `.git`, add `--repo <owner>/<repo>` too; owner and repo come from `jj git remote list`. A PR is a pushed bookmark, and stacked PRs target their parent's bookmark.

## Where jj differs from the git reflex

- There is no staging area and nothing is ever uncommitted. Every command snapshots your edits into `@`. Reshape with `jj split` and `jj squash`, not by choosing what to add.
- New files are tracked on the next command unless an ignore rule covers them. Write scratch files, logs, and decision trails outside the repository (a scratch directory or `/tmp`). Never add an ignore rule to the repository for your own artifacts; it would land in the change.
- Bookmarks are labels, not places. You do not work on one, and in-flight work usually has none. `@` is where you are. Bookmarks do not move when you add changes on top; move them yourself with `jj bookmark move`.
- Pushing a rewritten change is a force push. There is no flag, and jj does it without asking unless the remote moved unexpectedly.
- A rebase that conflicts still succeeds. The conflict is recorded in the change. Check `jj log -r 'conflicts() & (trunk()..@)'` and `jj st` after every rebase and fetch. When rebasing a chain whose bottom already merged, start from the first unmerged change (`jj rebase -s <first unmerged> -d 'trunk()'`) rather than replaying the already merged changes.
- There are no hooks. Run lint, typecheck, and tests yourself before every push.
- `trunk()` is the default remote bookmark. Read a file from trunk with `jj file show -r 'trunk()' <path>`, start a change on any commit with `jj new`, discard a change with `jj abandon`.
- Squash-merged PRs land on trunk as one change with `(#<pr>)` in the subject. The PR's individual changes are not in trunk's history; `gh pr view <pr>` has them.
