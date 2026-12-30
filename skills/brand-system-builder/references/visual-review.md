# Visual explorer, edits, and evaluation

The explorer is a structured working interface, not a decorative presentation. Reuse a real existing system (Storybook, documentation app, component preview) if it fits. Create a lightweight alternative only for a clear need. Follow the actual platform/framework, not a prescribed tech stack.

## Suggested information architecture
- Overview: brand identity, version, owners if known, decisions requiring review, links to canonical evidence.
- Foundation: role-based color palettes with actual swatches/contrast and themes, typography styles with live samples, spacing/grid, radii, icons, imagery and approved assets.
- Components: actual code-powered interactive examples, props/variants/status (normal, focus, error, disabled, loading as applicable), realistic content, responsive breakpoints and accessibility.
- Motion: run/pause, timing/curve parameters, reduced-motion fallback and performance checks.
- Voice and recipes: example copy, before/after, do/don't, practical layouts from approved components, brand-specific signature devices. Never label sample text as official if it is only illustrative.
- Context (world-model mode): audience and channel filters, approved versus unreviewed sources, brief composer, provenance and last review. Show only material the current role may access.
- Decisions: searchable timeline with scoped rationale, alternative/rejected choices, supersession, confidence and steward; link a rendered example to its applicable decision.
- Evals: task fixtures, production/exploration criteria and measured results, rule/receipt trace, failures and review queue; distinguish human judgments from executable checks and unrun tests.
- Changes: editable drafts or an explicit source-level editor, source reference per field, version/diff, validation results, pending review and history. Show whether edits have been persisted or only exist in session. Allow export of a structured patch for review if no backend/write permission. Keep the approved baseline and undo/rollback available.

If building an editable tool, never simulate permanent saves without clearly labeling them. Use the project's real canonical data and provided permission model if persistence is requested. Validate updates against the existing schema, reject broken references and invalid tokens; generate derived CSS/preview from canonical data. Avoid unrestricted writes/automatic publishing to external devices, GitHub, Figma, or customer channels. Mark preview vs published explicitly.

## Acceptance checks
For identity review, place representative and contrasting examples alongside each consequential hypothesis. Show the observed outcome, historical intent, desired future use and approval separately. Use the [designer interview](designer-interview.md) for unresolved choices and [brand fidelity](brand-fidelity.md) for transfer evaluation.

1. Compare visual examples with the original brand source at representative viewport sizes and themes. Review identity without relying on the logo alone.
2. Run existing visual regression, component, token and accessibility tests where authorized. Measure interaction/performance on representative hardware if the task requires it. State any untested claim.
3. Build a genuinely new small surface from the kit. Evaluate with a predefined rubric: recognizable brand, correct hierarchy/voice, correct component states, no invented hardcoded tokens, accessibility, and relevant goal/guardrail. Record objective results and the human's taste decision separately.
4. Exercise a harmless sample edit on a draft only: confirm validation, preview, export or saved draft as implemented, correct source mapping, and recovery. No live mutation just to demonstrate the feature.
5. For handoff, test the kit in a separate clean workspace with its intended dependencies and no private source assumptions when possible. A colleague should find the right files and make a valid new output without being taught the previous project's hidden context. If not tested, say so and provide a specific test procedure.
