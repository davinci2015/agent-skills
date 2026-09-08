---
name: jj
description: Version-control rules. A repository with a .jj directory is a Jujutsu (jj) repository and git is never run in it. Load before any change, rebase, push, PR, or history operation, and whenever you would have reached for a git command.
---

# jj

A repository with a `.jj` directory (look in the working directory and its ancestors) is a jj repository. Use jj there and never git, even when a `.git` directory is present alongside. Fall back to git only when no `.jj` directory exists. You know jj. For syntax, use `jj help <command>`, `jj help -k revsets`, and `jj help -k templates` rather than guessing. This file holds only the rules that apply here and the places where jj behaves differently from what a git habit expects.

## Rules

- **Workspaces belong to the user.** They created them by hand and decide what runs where. Work in the workspace you were started in. Never run `jj workspace add` or `jj workspace forget`, never delete a workspace directory, and never touch another workspace's `<name>@` change or the files under its directory.
- **Parallel writers share your working copy.** Two helpers editing at once corrupt each other's change. Serialize code-writing helpers, or give each a scratch directory outside the repository. A full second checkout, when truly needed, is a scratch clone in `/tmp`, never a workspace.
- **Cite change ids for identity, commit ids for exact content.** A change id survives rebases and edits. A verdict, verification, or review applies to a commit id, and a rebase voids it even though the change id is unchanged.
- **Never rewrite a change someone else has pulled or is reviewing.** Fix forward with a new change on top. Rewriting your own unreviewed work is normal.
- **Describe every change before it becomes a PR.** The canonical order for a bug fix is the failing test as its own change, then the fix.
- **`gh` needs help in a workspace without `.git`.** Pass `--repo <owner>/<repo>` on every `gh` call and `--head <bookmark>` on `gh pr create`. Owner and repo come from `jj git remote list`. A PR is a pushed bookmark, and stacked PRs target their parent's bookmark.

## Where jj differs from the git reflex

- There is no staging area and nothing is ever uncommitted. Every command snapshots your edits into `@`. Reshape with `jj split` and `jj squash`, not by choosing what to add.
- New files are tracked on the next command unless a `.gitignore` rule covers them. Scratch files, logs, and decision trails need the rule before you create them.
- Bookmarks are labels, not places. You do not work on one, and in-flight work usually has none. `@` is where you are. Bookmarks do not move when you add changes on top.
- Pushing a rewritten change is a force push. There is no flag, and jj does it without asking unless the remote moved unexpectedly.
- A rebase that conflicts still succeeds. The conflict is recorded in the change. Check `jj log -r 'conflicts()'` and `jj st` after every rebase and fetch.
- There are no hooks. Run lint, typecheck, and tests yourself before every push.
- `trunk()` is the default remote bookmark. Read a file from trunk with `jj file show`, start a change on any commit with `jj new`, and reverse any operation with `jj undo`.
- Squash-merged PRs land on trunk as one change with `(#<pr>)` in the subject. The PR's individual changes are not in trunk's history; `gh pr view` has them.
