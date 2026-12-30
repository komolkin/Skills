# Design logic

Use when translating evidence into decisions for situations the kit does not illustrate. Start from [intent analysis](intent-analysis.md). Capture rules that would change the next design, leaving raw values in their canonical source.

## From comparisons to choices

1. **Compare matched decisions.** Find similar tasks solved differently. Isolate the deciding condition and name remaining confounders. Filled, outline and text buttons may encode priority while destructive styling encodes consequence independently. Check a secondary destructive action before combining those axes.
2. **Consider a counterfactual.** Describe an alternative and what would change. Would adding a card to every section improve grouping or disrupt continuous reading? Label hypothetical effects and motives. An imagined alternative is never a documented rejection.
3. **Map trade-offs by scope.** Identify competing goals, the usual preference, when it reverses and supporting examples. Consider expression vs clarity, density vs space, novelty vs familiarity, decoration vs function, consistency vs variety and emotion vs neutrality. Omit unsupported preferences.
4. **Review with the author** using the [designer interview](designer-interview.md) when a consequential choice remains unresolved. Separate confirmation of past intent from permission to reuse.

## Write a transferable rule

State the condition, choice, purpose, limits, alternatives to avoid and exceptions. Include a positive example and a boundary case. Explain how to decide when no matching example exists. Reference evidence, applicable revision, status, owner and approval record when known.

Use **must** for obligations, **should** for defaults, **may** for options, **avoid** for departures requiring a reason and **never** for prohibitions. Derive force from applicable requirements or approved decisions. Label any proposed strength as provisional. Frequency or absence cannot establish a mandate or ban.

Illustrative continuation of OBS-042, assuming a reviewer has since resolved the legacy exception and an authorized steward approved the rule. Never fabricate that review in a real kit.

```yaml
id: RULE-018
scope: product / current theme
when: A temporary surface floats above the working area.
choice: Use the existing elevation style for the matching layer.
purpose: Distinguish the floating surface from content underneath.
examples: [popover, dropdown]
avoid: Adding shadows to static sections for decoration.
boundary: A persistent inline panel stays in the page hierarchy.
exceptions: []
strength: should
status: approved
evidenceIds: [OBS-042]
decisionId: DEC-018
```

For a new inspector, determine whether it overlays content or occupies layout space before choosing elevation. If docking changes that condition, reassess each state. Missing tokens or conflicting approved rules are gaps to surface.

## Apply in a new brief

Resolve the channel, task, audience, constraints and mode. Use the applicable approved revision, respect mandatory requirements and check scoped exceptions. Prefer existing components and supported local conventions. If several choices remain, use the relevant trade-off and record why. For an unresolved, low-impact choice, make the smallest reversible assumption and label it. Ask about consequential ambiguity. Keep exploration departures scoped to the brief.

Give reviewers a short trace from choice to condition, rule and evidence IDs, with uncertainty or exception where relevant. Keep internal analysis out of public deliverables. Review against [brand fidelity](brand-fidelity.md) when evaluation is requested.
