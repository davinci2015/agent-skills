---
name: engineering-principles
description: "Index of engineering principles for writing and reviewing high-quality, maintainable code. Invoke with /engineering-principles to load the principles index without poteto-mode playbooks."
disable-model-invocation: true
---

# Engineering Principles

**Sticky.** Once invoked, keep these principles active for the rest of the session whenever designing, writing, refactoring, debugging, or reviewing code. Opt out any time the user says so.

Read the linked leaf `SKILL.md` in full for any principle whose trigger matches the work in front of you. Only cite principles whose leaf you read this session and that actually changed a decision.

## Design and Structure

| Principle | Apply when | Rule |
|---|---|---|
| [Foundational Thinking](../principle-foundational-thinking/SKILL.md) | Before writing logic, choosing core types, or sequencing scaffold work | Get the data structures right first so downstream code becomes obvious. Check what concurrent actors share before sharing state. |
| [Model the Domain](../principle-model-the-domain/SKILL.md) | Writing stateful logic, heavy branching, or repeated shape assumptions across files | Encode the domain in a structure (state machine, discriminated union, table, reducer) instead of scattered conditionals. |
| [Redesign from First Principles](../principle-redesign-from-first-principles/SKILL.md) | Integrating a new requirement into an existing design | Redesign as if the requirement had been foundational from day one instead of bolting it on. |
| [Exhaust the Design Space](../principle-exhaust-the-design-space/SKILL.md) | Facing a novel UI interaction or architectural choice with no codebase precedent | Build 2-3 structurally distinct prototypes or sketches and compare side by side before committing ("design it twice"). |
| [Experience First](../principle-experience-first/SKILL.md) | Product, UX, or public/internal API ergonomics tradeoffs come up | Choose user, caller, and maintainer delight over implementation convenience; ship fewer polished capabilities over more rough ones. |

## Types and Boundaries

| Principle | Apply when | Rule |
|---|---|---|
| [Type System Discipline](../principle-type-system-discipline/SKILL.md) | Designing types or function signatures in any typed language | Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, exhaust variants, derive from authoritative schemas. |
| [Boundary Discipline](../principle-boundary-discipline/SKILL.md) | Wiring validation, error handling, or framework adapters | Validate and handle defensively at system boundaries; trust internal types and keep business logic in pure functions. |

## Simplicity and Maintainability

| Principle | Apply when | Rule |
|---|---|---|
| [Minimize Reader Load](../principle-minimize-reader-load/SKILL.md) | Shaping or reviewing code that is hard to trace | Cut layers between question and answer and shrink mutable scope. Collapse one-caller wrappers and derive instead of syncing state. |
| [Laziness Protocol](../principle-laziness-protocol/SKILL.md) | Refactoring, sizing a diff, or tempted to add layers or signal threading | Bias toward deletion, a flat call hierarchy, one source of truth per decision, and the smallest change that solves the problem. |
| [Subtract Before You Add](../principle-subtract-before-you-add/SKILL.md) | Sequencing an addition, refactor, or rewrite | Remove dead code, redundant guards, and stub references first, then build on the simpler base. |
| [Migrate Callers Then Delete Legacy APIs](../principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Introducing a new internal API while old callers still exist | Migrate all callers and delete the legacy API in the same wave instead of preserving compatibility layers. |
| [Encode Lessons in Structure](../principle-encode-lessons-in-structure/SKILL.md) | Catching a recurring rule, invariant, or review correction | Encode the rule as a type, lint, runtime check, or script instead of more prose. |

## State and Concurrency

| Principle | Apply when | Rule |
|---|---|---|
| [Separate Before Serializing Shared State](../principle-separate-before-serializing-shared-state/SKILL.md) | Concurrent actors might write the same file, key, store, or object | Eliminate shared mutable targets first. Serialize structurally only when one shared writer is a real invariant. |
| [Make Operations Idempotent](../principle-make-operations-idempotent/SKILL.md) | Designing commands, lifecycle transitions, or loops amid crashes and retries | Converge to the same end state regardless of partial prior runs or repeated execution. |

## Debugging and Verification

| Principle | Apply when | Rule |
|---|---|---|
| [Fix Root Causes](../principle-fix-root-causes/SKILL.md) | Debugging any defect | Reproduce first, trace to the root cause, grep for sibling instances, and resist symptom guards. |
| [Attack the Premise](../principle-attack-the-premise/SKILL.md) | Two or more fixes sharing one premise have failed the same gate | Write down the premise, count which actors hold the skew, and remove the asymmetry instead of writing another patch. |
| [Test Behavior, Not Implementation](../principle-test-behavior-not-implementation/SKILL.md) | Writing, changing, or keeping any test | Call the code the way its users do and assert literal observable outcomes. Delete or rewrite tests that pass when imports return `undefined`. |
| [Prove It Works](../principle-prove-it-works/SKILL.md) | Before declaring any task done | Verify against the real artifact and runtime path, never a proxy, self-report, or "it compiles". |

## Execution and Delivery

| Principle | Apply when | Rule |
|---|---|---|
| [Build the Lever](../principle-build-the-lever/SKILL.md) | Non-trivial edits, migrations, analyses, or repeatable checks | Build a small rerunnable script, codemod, generator, or check instead of doing the work by hand. |
| [Sequence Work into Verifiable Units](../principle-sequence-verifiable-units/SKILL.md) | Multi-step sweeps, migrations, or stacking changes and PRs | Split work into small units that each end in a green check, and order delivery so the sequence proves itself. |
| [Outcome-Oriented Execution](../principle-outcome-oriented-execution/SKILL.md) | Planned rewrites and migrations with explicit phase boundaries (not normal stacked PRs) | Converge on the target architecture instead of preserving throwaway compatibility states; declare scoped intermediate breakage explicitly. |
