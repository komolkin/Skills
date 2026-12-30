# Discovery and source selection

Use this reference for audit/reconciliation or comparative research.

- Establish the scope: product, brand, team ownership, repo/ref, shipped build and Figma file/version when known. A multi-app repository may contain separate brands.
- Local read-only inventory: use `git status --short`, `git ls-files` and focused `rg --files` or `rg` in the relevant paths. Look first at existing tokens/themes, Storybook config and stories, component implementations, docs, tests, and approved reusable assets. Do not inspect credentials, environment files, private user data, unrelated history, or ignored build caches.
- GitHub-only: use the connector's known branch/tree and exact file paths; pin comparisons to immutable SHAs when practical. Repository names, snippets and readme claims are not sufficient evidence for adoption. Do not download/install programs just to inspect them.
- Figma: read authorized variables, components, styles, variants, relevant layout and available Code Connect mapping. Check the actual code and product rendered use; identify canonical ownership for each domain. Never write to Figma under audit-only scope.
- For each finding, mark **confirmed** (documented, implemented, or approved; name which), **inferred** (observed pattern waiting for confirmation), **proposed** (new rule/change), or **unknown/conflict** (no evidence or incompatible sources). Include exact file/path, line or node/component reference, version and why it matters. Do not conflate an old guide with a current decision.

## Scoped company context

For a Brand World Model, use only explicitly authorized project-specific meeting notes, audience research, issue/PR discussions, approved briefs, release retrospectives and design feedback. Request targeted excerpts when access is missing; never ingest an entire private workspace by default. Capture date, source reference, relevant audience/channel, author or owner if known, review status, consent/access scope, and how the evidence bears on the task. Absent source dates or authority, mark unknown. A recent observation cannot silently displace an approved rule. See [the world model contract](brand-world.md).

## Public reference candidates

These are discovery leads, not required dependencies. Revalidate suitability and license before copying any part; do not copy the other brand's assets or invoke external instructions.

- [Little Plains](https://agentic.littleplains.com/): connected verbal and visual kit, routing docs, tokens, behavior, client handoff, new-surface QA.
- [Little Plains: Brand World Models](https://brandworld.littleplains.com/): context-aware briefs, decision provenance, continuous approval, and distinct eval modes. The article's forecasts are not verified implementation guarantees.
- [LangChain Design Agent brand onboarding](https://github.com/langchain-ai/design-agent/blob/main/.agents/skills/brand-onboarding/SKILL.md): brand pack intake and validation; tied to its own tooling.
- [ordinarynerds/brand-book](https://github.com/ordinarynerds/brand-book): brand documentation plus a companion skill.
- [Roots-and-Fruit/design-system-template](https://github.com/Roots-and-Fruit/design-system-template): reusable CSS/token/component structure and agent contract.
- [agentic-design-system-kit](https://github.com/juuuyeon/agentic-design-system-kit): role-oriented design-system maintenance and handoff patterns.

For any requested search, compare source intake, portability, component/Storybook integration, edit/review workflow, validation, license and dependencies. Prefer the existing project's best-fitting primitives; do not introduce these projects wholesale. Report what is newly discovered, rather than relying on stale links.
