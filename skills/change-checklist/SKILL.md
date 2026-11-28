---
name: change-checklist
description: "Pre-flight, implementation, and verification checklist built from the principle-* skills. Use before, during, and after any non-trivial code change, especially changes touching core modules, shared state, or contracts."
disable-model-invocation: true
---

# Change Checklist

Run these three gates in order on any non-trivial code change. Run the **Core and Shared-State Gate** whenever the change touches core abstractions, shared stores, persistence, concurrency, or public contracts.

Each item is self-contained. When sibling `principle-*` skills are installed beside this skill, read the linked file in full whenever a gate fires or a rule feels uncertain.

## Gate 1, Before Coding (Shape)

- **Name the data shape first.** Pick the structure that matches the domain (state machine, discriminated union, lookup table, reducer, normalized collection) instead of growing scattered booleans or `if/else` chains. See [Model the Domain](../principle-model-the-domain/SKILL.md) and [Foundational Thinking](../principle-foundational-thinking/SKILL.md).
- **Check ownership and sharing.** Ask what happens if two actors, components, requests, or tabs touch the same state concurrently. If the answer is not "nothing", stop and run the Core and Shared-State Gate below.
- **Prefer subtraction.** Look for dead branches, legacy compatibility paths, and one-caller wrappers to delete before adding new code. See [Laziness Protocol](../principle-laziness-protocol/SKILL.md).

## Gate 2, While Coding (Boundaries and Clarity)

- **Parse once at the boundary, trust inside.** Validate external input (RPC, HTTP, JSON, config, URLs, DB rows) where it enters and turn it into typed domain values. Keep business logic pure and free of wire or framework assumptions. Do not scrape internal error strings across layers. See [Boundary Discipline](../principle-boundary-discipline/SKILL.md).
- **Make illegal states unrepresentable.** Replace optional-field bags with sum types, keep switches exhaustive, derive types from authoritative schemas, and reject `any`/unsafe casts. See [Type System Discipline](../principle-type-system-discipline/SKILL.md).
- **Derive instead of sync.** Keep mutable state minimal and single-sourced. If two flags, maps, or files must stay in sync by convention, collapse them into one source of truth. See [Minimize Reader Load](../principle-minimize-reader-load/SKILL.md).
- **Keep the diff flat and local.** Avoid threading a new signal through 4+ layers when a direct path exists. Consolidate duplicated rules into one helper. See [Laziness Protocol](../principle-laziness-protocol/SKILL.md).
- **Fix root causes, not symptoms.** When fixing a bug, trace to the cause, grep for sibling instances of the same pattern, and resist nil-check patches or comments justifying a workaround. See [Fix Root Causes](../principle-fix-root-causes/SKILL.md).

## Gate 3, Before Declaring Done (Proof)

- **Test behavior, not implementation.** Call the code the way its users do and assert literal observable outcomes. Reject tests that only assert mock calls, weak checks (`toBeTruthy`, `!Contains(wrong)`), or stubbed boundaries that hide real lifecycle interactions. See [Test Behavior, Not Implementation](../principle-test-behavior-not-implementation/SKILL.md).
- **Prove it works on the real path.** Run the real check (tests, typecheck, lint, live app or end-to-end flow) and inspect the actual output, not a proxy or "it compiles". See [Prove It Works](../principle-prove-it-works/SKILL.md).
- **Reread the diff for slop.** Delete dead branches, stale comments, unused flags, and speculative guards before handing off.

## Core and Shared-State Gate

Apply all items below when modifying core modules, shared stores, database transactions, lifecycle ownership, or cross-service contracts.

- **Separate before serializing shared state.** Ask whether concurrent actors truly need the same mutable object. Give each actor its own owned state first; only when one shared writer is a real invariant, serialize structurally (DB lock, atomic CAS, exclusive ownership). Never rely on convention. See [Separate Before Serializing Shared State](../principle-separate-before-serializing-shared-state/SKILL.md).
- **Make state transitions idempotent and crash-safe.** Check what happens if the operation runs twice, retries after a partial failure, or races with a refresh/reload/unmount. Ensure re-execution converges to the same end state. See [Make Operations Idempotent](../principle-make-operations-idempotent/SKILL.md).
- **Redesign instead of bolting on.** If a new requirement forces awkward flags, side-maps, or special cases across callers, step back and reshape the abstraction as if the requirement had been foundational from day one. See [Redesign from First Principles](../principle-redesign-from-first-principles/SKILL.md).
- **Subtract before you add.** Remove obsolete code paths and legacy shapes in a clean first step, then build on the simpler base. See [Subtract Before You Add](../principle-subtract-before-you-add/SKILL.md).
- **Encode recurring invariants in structure.** If the change relies on a rule a future author could silently break, enforce it with a type, schema constraint, boundary test, or lint rule instead of prose. See [Encode Lessons in Structure](../principle-encode-lessons-in-structure/SKILL.md).

## Triggered Principles

Apply these only when the trigger matches.

| Trigger | Principle | Rule |
|---|---|---|
| Two or more fixes sharing one premise failed the same gate | [Attack the Premise](../principle-attack-the-premise/SKILL.md) | Write down the shared premise, count which actors hold the skew, and remove the asymmetry instead of patching around it. |
| Replacing an internal API that still has callers | [Migrate Callers Then Delete Legacy APIs](../principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Migrate all internal callers and delete the old API in the same wave instead of keeping compatibility layers. |
| Multi-step sweep, migration, or stacked PRs/changes | [Sequence Work into Verifiable Units](../principle-sequence-verifiable-units/SKILL.md) | Split into small units that each end in a green check, and stack them so the order proves itself (failing test before fix, subtraction before reshape). |
| Planned rewrite with explicit phase boundaries (do not use on normal stacked PRs) | [Outcome-Oriented Execution](../principle-outcome-oriented-execution/SKILL.md) | Converge on the target architecture instead of preserving throwaway compatibility states; declare scoped intermediate breakage explicitly. |
| Novel UI interaction or architectural choice with no codebase precedent | [Exhaust the Design Space](../principle-exhaust-the-design-space/SKILL.md) | Build 2 to 3 structurally distinct prototypes and compare side by side before committing. |
| Product, UX, or public API-ergonomics tradeoff | [Experience First](../principle-experience-first/SKILL.md) | Choose user and consumer delight over implementation convenience; ship fewer polished controls over more rough ones. |
| Non-trivial repeatable edit, migration, analysis, or verification check | [Build the Lever](../principle-build-the-lever/SKILL.md) | Write a small rerunnable script, codemod, or check instead of doing the work by hand. |
