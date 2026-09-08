# Execute with the tools available

Skills describe the work. Use the current environment's tools to carry it out; do not assume a particular tool name, agent registry, model vendor, transcript layout, or scheduler.

## Load instructions

Resolve paths relative to the file containing them. A sibling skill is at `<skills directory>/<name>/SKILL.md`. Read it directly when a skill invocation command is unavailable or its discovery metadata hides it. Preserve existing frontmatter. Give helpers absolute paths to the instructions and input files they need; give remote helpers the contents when they cannot access those paths.

## Helpers and models

Read `models.example.md` for the role contract and `~/.config/pstack/models.md` if present. Use only models the current environment can actually run. Report substitutions and unavailable model diversity. Repeated runs on one model are separate attempts, not cross-family evidence.

Run independent helpers concurrently within the available limit and keep doing useful work while they run. Read-only is a restriction on what a helper does. Preserve the tool access needed to inspect evidence, including connectors; use an enforced read-only mode when it supports those reads. Never broaden permissions to make a skill work. If helpers are unavailable or disallowed, perform separate sequential passes and report the lost independence. A gate requiring an independent verifier remains unverified until one is available.

For repository changes, read `../../jj/SKILL.md` first. Writers stay in their assigned workspace and serialize shared writes. Isolate competing attempts in scratch directories or clones; never create or remove the user's workspaces. Record a scratch clone's baseline, return its changes as artifacts, then integrate and verify in the assigned workspace.

## History and evidence

Use the conversation/history interface or transcript path exposed by the environment. Confirm the session and project from metadata before reading. Keep searches within the user's requested project, topic, and time range; do not scan unrelated conversations. Inspect the actual format before parsing it. If history is unavailable, use the visible conversation or supplied exports and name the coverage gap. A digest cannot prove tool calls or file reads that it does not contain.

## Continued work

Use an available event watcher or scheduler for a requested long run. Persist the objective, stop condition, and current state outside the repository. If no scheduler exists, continue within the active session, using bounded waits when needed. Before the session ends, leave a concrete resume point; do not promise a future wake that has not been scheduled. Stop on the user's stop or the agreed completion condition. Routine ticks stay quiet unless the user requested periodic reports or something meaningful changed.
