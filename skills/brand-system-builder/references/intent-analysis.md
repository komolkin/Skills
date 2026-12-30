# Assessing designer intent

Use for consequential patterns, suspected defects and exceptions. A repeated outcome can originate in one inherited default. An isolated departure can be deliberate. Preserve uncertainty when the evidence cannot distinguish them.

## Separate three accounts

- **As implemented** records what currently renders or ships, including constraints and drift.
- **As intended** records what the author chose at the time and why, with attribution. Keep inferred explanations explicitly hypothetical.
- **As desired** records what should carry forward, by scope, owner and approval status. A historical choice can be retired. A former workaround can become an approved signature.

Keep these accounts alongside each other. For instance, a specified brand font, a system fallback in production and a future migration conditional on licensing can all be accurate. An aspiration grants no rights to use the font.

## Investigate competing explanations

1. **Provenance.** Trace rendered property through component, override, semantic alias and primitive to design variable, library, platform or local value. Look for explicit choices, documented rationale and original defaults at the relevant version. A custom token supports systematic use but cannot establish aesthetic motivation.
2. **Independent repetition.** Separate instances, implementations and independent design choices. Eighty instances of one button show reach. If code and Figma derive from the same template, count the common origin once. Leave the number of decisions unknown when necessary.
3. **Systematicity.** Compare scales, geometry, calculated values, box model, rounding and optical corrections. A 15 px inset plus a 1 px border may preserve a 16 px outer-edge distance. Check the actual geometry before suggesting normalization.
4. **Context sensitivity.** Vary one condition where possible. Compare purpose, priority, content, interactivity, layer, lifetime, channel, theme and viewport. State which conditions predict a change and which remain confounded.
5. **History.** Within authorized history, look for deliberate overrides, rejected alternatives, reversions after review, corrected deviations, survival across redesigns and incomplete migrations. Recency alone cannot resolve authority.
6. **Counterexamples.** Search where the hypothesis should apply and where it should stop. Centered empty states or campaign heroes may narrow a left-alignment rule to sequential reading. Recheck the narrowed claim. Preserve unexplained contradictions instead of inventing exceptions.
7. **Alternatives.** Compare plausible design, content, technical, historical and accidental explanations. Identify evidence for and against each and what would distinguish them. For a 1200 px container, inspect grid choices, framework defaults, asset limits and template history. Missing motion alone establishes no prohibition.

Weight sources by the question. Rendered use is strongest for visible outcomes, source and dependencies for mechanics, dated author accounts and reviewed decisions for intent, and current authorized standards for future use. A screenshot cannot establish motive. If sources disagree, cite their scopes and revisions and leave unresolved authority visible.

## Classify and act

Record origin separately from current role. Multiple labels can apply.

| Finding | Disposition |
|---|---|
| Design principle | Apply within approved scope. Suggest an inferred principle for review. |
| Design convention | Reuse an established local pattern where appropriate. |
| Signature device | Preserve distinctive usage and restraint. |
| Contextual decision | Reuse only under comparable conditions. |
| Creative exception | Preserve its boundary. Investigate before extending it. |
| Technical constraint | Document the dependency and when it ceases to apply. |
| Inherited default | Exclude from identity claims unless independently adopted. |
| Legacy decision | Keep historical evidence separate until current applicability is established. |
| Implementation drift | Flag divergence from an applicable standard and cite both versions. |
| Defect | Require evidence of failure against a requirement or expected behavior. Exclude confirmed defects from reusable guidance. |
| Incidental property | Exclude from generalization, retaining relevant uncertainty. |
| Unknown | Investigate if consequential, otherwise leave open. |

Use **apply**, **reuse**, **suggest**, **preserve**, **investigate**, **flag** or **exclude** as the next action. Reusing an existing component does not endorse all its details. Flag potential accessibility or functional failures even when universal. Never propagate known failures or silently repair the project during analysis.

### Edge cases

- An asymmetric icon shifted 2 px in both frame and component may need optical centering. Compare silhouettes before proposing a correction. Never transfer that offset to every icon.
- An image breaking the grid at several widths while text stays aligned may be expressive. Check cropping, overflow and other compositions before deciding.
- A lone local #171718 beside semantic #171717 is a possible discrepancy. Preserve the observed value without creating a new brand token or merging the two.
- A shared outline reset can remove visible keyboard focus everywhere. Inspect alternative focus indicators and applicable states. Flag risk when evidence is incomplete.

## Record uncertainty

Rate **observation**, **intent** and **generalization** independently as high, medium, low or unknown. Explain the evidence for each. High requires strong evidence for that specific claim, medium has partial support, low has weak or conflicting support, unknown lacks a basis. Avoid invented percentages. Track approval independently. Even high confidence grants no approval.

Example of a compact internal record with illustrative IDs. Resolve IDs to actual paths or nodes and revisions in the evidence inventory.

```yaml
id: OBS-042
scope: product / dashboard and settings
asImplemented: Embedded cards are flat. Popovers cast shadows.
evidenceIds: [SRC-card, SRC-popover, SRC-theme]
counterexamples: [SRC-legacy-dashboard]
origin: unknown
role: design-convention
hypotheses:
  - Shadows may distinguish temporary layers.
  - Component library defaults may explain both styles.
assessment:
  observation: high (rendered examples match source)
  intent: unknown (no rationale or default comparison)
  generalization: low (legacy exception unresolved)
asIntended: unknown
asDesired: unknown
status: inferred
approval: unreviewed
nextAction: investigate
```

Link any resulting [decision rule](design-logic.md) back to this record. Keep the original observation intact when review changes the interpretation.
