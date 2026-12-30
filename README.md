![Bright pink Skills logo in thorn-like lettering on a dark gray background](assets/skills.png)

# Skills

A collection of AI agent skills for design work. Each folder under [skills](skills) is a self-contained skill you can use independently.

## Catalog

| Skill | What it does | Status |
| --- | --- | --- |
| [Brand System Builder](skills/brand-system-builder/SKILL.md) | Extract visual patterns and design decisions from an existing project, review uncertain findings with the designer and build a reusable brand kit. | [In development](evals/brand-system-builder/CHANGELOG.md) |

## Use a skill

Copy the entire skill folder, including its references, into your agent's skills directory. For local Codex, the destination for Brand System Builder is `~/.codex/skills/brand-system-builder/`. If you already have a copy, review the differences before replacing it. Updating this repository leaves installed copies unchanged.

Try an audit first in a project you can share with your agent.

> Use $brand-system-builder to audit this project's visual identity. Show three recurring patterns, the evidence for each and any plausible technical explanations. Identify one decision I should confirm before reusing it. Leave the project unchanged.

The skill works with the evidence you provide. GitHub and Figma access are optional. The current [evaluation plan](evals/brand-system-builder/README.md) lists scenarios still to run.

## Develop and share

1. Add a folder under `skills/<skill-name>/` with a `SKILL.md` entry point. Keep any required references and assets inside that folder.
2. Add a catalog entry, realistic briefs in `evals/<skill-name>/README.md` and a per-skill changelog alongside them.
3. Record what changed, compare behavior with the previous revision and document remaining limitations. Use synthetic or explicitly shareable examples. Keep private materials, credentials and client exports out of the repository.
4. Share a link to the skill folder at a specific commit for reproducible results. Release to installed environments separately after approval.

For feedback, include the skill name, revision, a sanitized brief, expected behavior and what happened.

## Inspiration

Brand System Builder draws on Little Plains' [Agentic Brand Systems](https://agentic.littleplains.com/) and [Brand World Models](https://brandworld.littleplains.com/).

## Demo and validation

The [Field Studio example](examples/brand-system-builder/field-studio/README.md) is a fictional, shareable product and worked audit. Open the [review page](examples/brand-system-builder/field-studio/review.html) from a local checkout to compare the original notes surface with a settings draft. No client assets or private records are included.

Run `python3 scripts/check_field_studio.py` from the repository root to reproduce the objective checks. The [evaluation results](evals/brand-system-builder/results-field-studio.md) distinguish static checks from independent behavioral testing and pending visual review.
