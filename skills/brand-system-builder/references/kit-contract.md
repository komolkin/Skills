# Portable agentic brand kit contract

Adapt to existing project conventions. Keep approved values and logic canonical; use links/mappings rather than divergent copies. For a new kit, an illustrative structure is:

```
brand/
  README.md               human and agent entry point, ownership, adoption
  manifest.json           brand, version and inventory of canonical sources
  strategy.md             positioning, audience, promise, non-goals
  voice.md                vocabulary, tone, examples, what not to say
  principles.md           decisions, rationale, boundaries, exceptions
  visual/
    art-direction.md      visual grammar, composition, imagery rules
    dna.md                core, channel and surface traits with examples
    tokens.json           canonical only if no established source
    motion.md             timing/easing and behaviors; fallback
  assets/                 approved reusable assets or explicit source refs
  components.md           actual imports, state/variant map and recipes
  decisions.md            dated reviewed changes and unresolved questions
  examples/               representative layouts and cross-channel recipes
  agent-skill/
    SKILL.md              brand-specific task router, no hidden dependencies
  explorer/               optional visual page or references to existing one
  verification.md         reproducible checks and adoption acceptance
```

This shape is not mandatory. A project with a strong existing design system may need only a router, missing rationale and evidence mapping, not another folder of token files. Existing components should remain the actual reusable library. Do not create placeholder files that will mislead a teammate.

Document for each canonical source the scope, relative path or accessible authorized reference, revision, owner if known, and confirmed/inferred/proposed/unknown status. For a new manifest, use a small JSON object with `schemaVersion`, `brand`, `version`, and `sources` entries containing `role`, `path`, `status`, and optional `revision`. Keep paths portable and file-scope; external references must be intended for recipients. Missing entries belong in a separate gaps list, not fabricated files. If source lives outside kit and a client requires self-contained offline adoption, generate a permitted package at an agreed version and include relevant attribution/license information.

## Visual DNA and design logic

For small kits, keep the [visual profile](visual-dna.md) in art direction and [decision rules](design-logic.md) in principles.md. Split only when useful. Larger kits can separate composition, typography, color behavior and signature devices under visual/, and principles, decision rules, trade-offs, exceptions and anti-patterns under intelligence/. Map existing equivalents in the manifest. Avoid duplicating canonical rules.

Keep source references, [observations](intent-analysis.md) and open questions in the existing evidence inventory or an internal evidence/ directory. Link observation → rule → reviewed decision by stable IDs. Retain approved and rejected examples with scope and reasons when known. Route agents to the applicable profile, current rules and examples for the task. Export only authorized material and ensure recipient-facing references resolve without private records.

## Optional world-model extension

Keep the existing kit and add only missing layers. Extend the manifest with scope, access classification, owners, approved revision, and pointers for contextual records, decisions, and eval cases. Use a portable contextual index rather than exporting private transcripts. See [the world model contract](brand-world.md) for record formats, task resolution and verification. Export a reviewed client-safe subset independently of internal context. A small project can begin with Markdown/JSON, no database or MCP server required.

## Human and agent experience

- README: what is included, where decisions live, how to preview/build, where to update, how to contribute, source-of-truth ownership, version/change policy, where to ask about new cases.
- Router (brand-specific SKILL.md): use name/description specific to the brand, brief instructions to resolve kit relative to the skill, and read only resources relevant to this task. Include actual imports/component examples, approved voice and visual rules, when to reuse vs propose a new pattern, how to run checks, and what to do if a gap is encountered. No private accounts, paths, credentials, or assumed integrations. For a compatible agent, package the folder or place a project-owned copy in the supported skill directory when requested. Document both agent-assisted and manual usage. Do not replace agents' global instructions.
- Client handoff: export package for approved client only; separate brand-specific content from reusable neutral framework. Verify fonts/asset permissions, remove internal notes and private linked resources if not approved, ensure the client owns the copies or references. A client should be able to use its own agents and repo without the original author's login. Include a real example and a narrow installation/activation instruction, not a giant copied repo.
- Adopting across brands: each keeps its own values, assets, approved strategy, and decisions. Reuse schema, explorer components, checks, and authoring workflow; never mix tokens/voice assets across clients unless expressly authorized. Each kit can evolve independently.

## Verification

Trace a small set of representative elements from explorer -> canonical source -> live component and back. Verify actual links/imports, aliases and theme values; check no duplicate definitions or dangling assets. Exercise a fresh task and record the commands, result, and unresolved gaps. Team members should be able to find a rule and demonstrate how it changes a decision without asking the original designer.
