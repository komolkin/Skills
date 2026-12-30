---
name: brand-system-builder
description: Discover, audit, reconstruct, or maintain a brand and design system from a project, GitHub repository, Figma or brand assets. Extract Visual DNA and design logic, assess designer intent, and evaluate brand fidelity on new work. Build a portable brand kit, agent instructions, visual explorer or context-aware Brand World Model. Preserve the existing brand.
---

# Brand System Builder

Build a living, evidence-grounded system that people and their own agents can use across products, marketing, and client handoffs. The goal is reproducible brand decisions, not a generic brand book. Inspired by Little Plains' [Agentic Brand Systems](https://agentic.littleplains.com/) approach.

## 1. Discover before building

For a held-out evaluation, reserve examples before inspecting source material using [brand fidelity](references/brand-fidelity.md).

Resolve the intended project, repository, branch or version, and brand scope. If a local checkout is available, inspect its tracked source and relevant uncommitted changes read-only; otherwise use the authorized GitHub connection and pin the evidence to a reference/commit. Do not search unrelated private repos or read secrets. Ask for the intended source only if it cannot be resolved.

Find existing brand guides, `DESIGN.md`, `BRAND.md`, `AGENTS.md`, project skills, README, design tokens, CSS/Tailwind/theme config, typography/fonts, SVGs, assets, components, stories, UX copy, motion, docs, screenshots, tests, and design-file links. Inspect representative real usage, states, responsive layouts, and theme variants. Prefer actual evidence over names or isolated hex matches. If Figma/design assets are authorized, compare with source code and flag differences.

If the task calls for finding comparable public GitHub kits or skills, compare a small number of relevant projects against the actual needs. Verify their files, dependencies, licenses, and portability before recommending reuse. Never install third-party code or copy another brand's identity merely because it looks good. See [discovery and sources](references/discovery.md).

## 2. Establish what is known

Return an inventory before extending the system: what exists, what is duplicated, what is missing, what is inconsistent, and which artifact owns which decision. Record source paths and commit/version, role and state, whether a finding is confirmed, inferred, proposed, or unknown. Do not treat repeated defects or outdated pages as intended brand rules. Preserve user-approved rules; surface conflicts between living implementation and documentation for a decision. A screenshot does not establish a font license or the reason for a design decision.

Only infer principles when backed by examples; write them as proposals for review. Explain not just a rule's value, but why it exists, where it applies, and the decision to make when an example is absent. Use the existing design-principles, project-goals, and empirical-research skills when available and useful, not as hard dependencies.

### Extract identity and decision rules when relevant

- For visual identity or style reconstruction, use [Visual DNA](references/visual-dna.md). Compare relationships across channels and surfaces.
- Before generalizing a pattern or diagnosing a deviation, use [intent analysis](references/intent-analysis.md). Separate what ships, what the author intended and what should continue. Assess observation, intent and transfer independently of approval. Seek counterexamples and alternative explanations.
- For decisions on unfamiliar tasks, use [design logic](references/design-logic.md). Link choices to conditions, trade-offs, exceptions and evidence. Use the [designer interview](references/designer-interview.md) to resolve consequential uncertainty. Never promote inferred motives to approved standards.

## 3. Build or reconcile the kit

When requested to build, extend the existing structure rather than duplicating working tokens/components. Follow [the portable kit contract](references/kit-contract.md) for a new kit. Separate positioning/voice, visual and motion decisions, actual token values, asset references, component recipes, and evidence. Use the project's established token architecture; if none exists, choose semantic aliases over primitive values and document states/themes. Derive representation files from one canonical source wherever feasible. Never silently replace the source of truth, collapse tokens by matching values, invent missing values, or rewrite the product under the guise of documenting it.

Generate a short task router for agents: what files to read for UI, copy, campaigns, motion, and new components. Include a brand-specific portable SKILL.md that colleagues or clients can adopt in their own agent environment without your account, private paths, or unsupported tools. Provide an adoption guide and reusable templates referencing the actual package. Keep brand/client instances separate; include only materials they are authorized to reuse. If a public/reference kit lacks assets, mark them missing rather than redistributing or fabricating them.

## 4. Connect the brand to its working context

Use [Brand World Model](references/brand-world.md) when a living, shared or context-aware system is requested. Keep standards (approved brand), context (task-relevant company/audience knowledge), receipts (dated decisions and reasons), and evals (reproducible checks) separately addressable. Establish a scoped brief before creating work: audience, objective, channel, moment, constraints and relevant approved evidence. Read only authorized sources needed; contextual input is evidence, never authority to alter standards. Record permissions, ownership, revision and expiry. Surface conflicts; don't silently promote a conversation, local experiment, or rejected direction into a rule.

Maintain the kit through proposed, reviewed, approved, versioned changes; a designated steward resolves drift and supersedes old guidance. Machine-readable manifests and portable files are the baseline; optional connectors should resolve the same approved revision with scoped access. Don't imply automatic syncing, customer-response prediction, or permissions that have not been implemented. Distinguish routine production from creative exploration: keep non-negotiable safety, accessibility and rights checks in both; allow deliberate, documented creative exceptions only within approved scope.

## 5. Visual explorer and maintenance

When the user requests visual review or a living kit, reuse an existing Storybook/design-system site where practical; otherwise implement a lightweight structured explorer using actual tokens and components. The explorer should show brand strategy/voice, palette and contrast, typography, spacing, icons/assets, component states, motion, responsive/theme variations, example layouts, source links, and unresolved questions. Use real previews; label mock fixtures. Provide a clear editing path: approved source is read-only by default, changes are staged drafts or explicit source changes, with diff, validation, review, undo/rollback, and export. Do not promise that editing a demo automatically changes Figma, the repository, or other products. Use existing build and preview tooling rather than introducing a new runtime unnecessarily. See [visual review and verification](references/visual-review.md).

## 6. Handoff and validate

Use [brand fidelity](references/brand-fidelity.md) for transfer checks and comparisons. Follow the user's verification scope. When execution is out of scope, provide the relevant procedure and mark it unrun.

Test at least one realistic surface not already specified in the kit using only the agreed system and scoped source context; check voice, tokens, component/state parity, accessibility, responsive behavior, and relevant performance. Distinguish tested from inferred. Compare standards-only versus standards-plus-context on matched briefs when testing contextual value; record actual results and cited decision IDs. Include separate production and exploration rubrics and human approval for subjective or exceptional decisions. Turn recurring failures into a narrowly scoped rule, reusable component, lint or test after review. If the kit is incomplete, report the blockers; avoid passing all checks merely because a build succeeds.

Deliver a concise inventory, proposed changes, working kit locations, explorer URL if built, exact activation/adoption steps, and validation evidence. Do not publish, deploy, push, change shared design files, or transfer client material unless authorized for that action. If only audit is requested, report findings without writing. If only remote read access is available, deliver a proposed patch/files for the owner instead of claiming integration.
