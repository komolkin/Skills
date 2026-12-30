# Context-aware brand world model

Read when asked to build, connect, maintain or test a living brand system. Inspired by [Brand World Models](https://brandworld.littleplains.com/) (Little Plains). Implement the smallest useful system; the article's predictions are hypotheses, not available capabilities.

## Data contract
Map these roles onto existing sources instead of duplicating them:
- Standards: approved positioning, voice, design tokens, components, motion, claims, examples, rights and constraints. Pin a version and identify canonical owners.
- Context: bounded evidence about audiences, market, project, channel, timing, objectives, objections, and outcomes. Capture summaries with provenance, not a bulk copy of private messages. Give each record a stable ID, provenance, observedAt, scope, access classification, verification status, review/expiry date.
- Receipts: durable decision history that explains applicability and rationale. Example schema (adapt to existing conventions): id, title, decidedAt, scope, status (proposed/approved/rejected/superseded), rationale, alternatives, evidenceIds, owner, approver, supersedes, exceptionScope, expiresAt. Unknown data stays unknown; preserve prior versions. Rejected decisions and one-off examples are not reusable rules.
- Evals: versioned cases keyed to standards and receipts. Each case specifies brief, expected criteria, fixtures, method, severity, baseline, pass condition, mode, evidence and result. Use stable IDs across references and review a missing or contradictory source before reuse.

A manifest maps layers to relative paths or approved connector references, explicit revision, visibility, owner and update method. Structure a new kit with context/ (audiences, channels, briefs), decisions/ (or existing decisions.md), evals/ (fixtures, rubrics, results); no empty directories solely for compliance. Keep confidential context and client exports separate.

## Task routing
1. Resolve brand, project, exact deliverable, intended audience, purpose, timeline/channel, and production or exploration. Expose a short brief for the user/team to inspect; use already-known context, ask only for consequential missing details.
2. Load relevant standards and narrow contextual evidence, respecting client/team permissions. Prefer applicable approved current decisions; use evidence to select among allowed options, not rewrite policy. Flag conflicts and unresolved exceptions, stale data and unsupported claims.
3. Produce the artifact with a trace of key source IDs and revision. Keep confidential context out of customer-facing outputs; provide a separate reviewer-facing trace.
4. Evaluate against the task brief and approved brand criteria; record objective checks separately from human creative judgments. Do not equate style conformity with customer response. Customer response requires measured outcomes or an explicitly marked hypothesis.

## Collaborative maintenance
Maintain steward (approve shared standards), contributor (propose changes), and consumer (read approved material) roles, adapting actual access controls to the team. Role labels alone are not authorization. A connector or service may retrieve scoped content from a given revision only if actually configured and permitted. Use owner-held portable formats, an export of approved materials, and an optional shared service rather than making an agent account a hidden dependency. Verify access denial and revision consistency when implementing a service.

Feedback intake -> propose small patch with evidence/rationale and impact -> preview/diff -> validate -> authorized review -> version release -> retire superseded record and notify only through approved workflow. Keep draft/approved/retired distinct. New meeting notes, experiments or outputs propose changes; they do not automatically update canonical state. Provide rollback and an audit trail. Keep proposed experiments isolated to their task unless explicitly promoted by steward. Never publish or sync beyond granted scope.

## Evaluation modes
- Production: repeatable jobs; hard checks for valid assets, legal claims, token/component usage, accessibility, responsive layout and factual content; rubric for brand expression, audience fit and purpose with approved examples/non-examples. Require human disposition when uncertain.
- Exploration: generate distinct directions; judge originality, audience fit and retained signature attributes. Weigh departures by rationale rather than visual similarity. Record the intended exception and scope, and keep it out of the approved baseline until reviewed. Non-negotiable legal, privacy, accessibility and asset-rights constraints remain.
- System quality: check missing references, incompatible rules, expired exceptions, stale context, and role access. Use real representative requests that previously failed as regression cases, plus held-out briefs.
- Measure context benefit: compare existing kit only vs identical model/brief/constraints with authorized contextual evidence. Include at least two contrasting audiences or touchpoints if relevant. Predefine pass thresholds and human rubric, record outputs and actual results side-by-side, note limitations and avoid claiming improvement without evidence. Test that a new agent can find the correct revision, trace why it used a rule, and identify when it should ask rather than invent.
