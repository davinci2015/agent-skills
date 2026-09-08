# Code Archaeology (jj + in-repo)

## What this source contains

- Change history (descriptions, dates, authors, diffs)
- PR descriptions, review comments, and discussion threads (via `gh`)
- Inline code comments, TODOs, FIXMEs, deprecation notes
- ADRs (architectural decision records) if the repo keeps them
- Tests. Names and assertions often encode the edge cases that motivated a change
- Related files modified in the same changes (co-change signal)
- CHANGELOG entries, release notes in the repo
- Issue/ticket IDs mentioned in descriptions and PR bodies

The most trustworthy source, tied directly to the code, and the most complete. Everything that went through the repo should be here.

## How to search it

Expand the seed change list:

```bash
# Full history of the file
jj log -r 'files("<file>")' --no-graph -T 'change_id.short() ++ " " ++ description.first_line() ++ "\n"'

# Pickaxe: changes that added or removed this exact text
jj log -r 'diff_lines(substring:"<exact_string_from_code>") & files("<file>")'

# Or for patterns:
jj log -r 'diff_lines(regex:"<regex>") & files("<file>")'

# Who wrote each line and in which change
jj file annotate -r @ <file> | sed -n '<start>,<end>p'

# The full diff of a specific change
jj show <change>

# Changes between two points affecting this file
jj log -r '<old>..<new> & files("<file>")' -p
```

For each substantive change, pull the PR context:

```bash
# Find the PR number in the description of the squash-merged change on trunk
jj log -r <change> --no-graph -T description

# Full PR context: body, review comments, linked issues
gh pr view <number> --json title,body,author,createdAt,mergedAt,labels,closingIssuesReferences,comments,reviews,files

# The --json reviews and comments fields are where the real signal is
```

Look for out-of-band docs:

```bash
# ADRs often live in docs/adr/ or similar
rg -l -i 'architecture.decision' --glob '*.md'

# TODOs and FIXMEs near the target
rg -n -C2 '(TODO|FIXME|HACK|XXX|NOTE)' <target_file>

# Related tests. Names often encode the "why"
rg -l '<symbol>' --glob '*test*'
```

## What good evidence looks like here

- A PR description that explains the problem being solved, not just the change ("This fixes the pagination bug that caused X")
- A long review thread where alternatives were debated
- An inline comment near the target line that explains a non-obvious constraint
- A test named `test_handles_edge_case_when_X` that reveals an edge case motivating the code
- A description that references a ticket or incident ID
- A CHANGELOG entry that summarizes the user-visible rationale

## Common pitfalls

- **Squash-merge flatlands.** If the repo squashes PRs, the individual changes from the PR bookmark are not in trunk's history. Fall back to PR body and comments.
- **Misleading descriptions.** "Small refactor" sometimes hides an intentional behavior change. Look at the diff, not the message.
- **Cargo-culted patterns.** The author may have copied a pattern without understanding why. Check if the pattern originated earlier in the codebase and investigate *that* change.
- **Bot changes and auto-merges.** Dependabot, Renovate, and automated backports usually don't carry motivation. Skip them when trying to find intent.
- **Treating code as evidence of intent.** The code itself isn't evidence for why it exists. Evidence comes from descriptions, PRs, comments, tests, docs. Don't cite "the function is named X" as evidence of intent.

## What to return

Every change/PR/comment that bears on the question, with:
- The exact text (quoted)
- The change id / PR number / file:line
- Author and date
- Whether it's direct (explicitly addresses the question) or circumstantial
