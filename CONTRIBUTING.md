# Contributing

Thanks for helping. Bug reports, rule proposals, and pull requests are all welcome.

## Before you open an issue

- Bug in a skill's advice: use the bug report form. Include the prompt you gave the agent and what it told you to do.
- New rule or playbook: use the rule proposal form. A rule needs a source, such as a shipping app, a platform guideline, or an API doc.

## What a good rule looks like

Each skill is a set of short, checkable rules. A rule gets merged when it:

1. Says exactly what to do, with the widget, API, or screen it applies to.
2. Links to its evidence: an App Store or Play guideline, a Flutter or platform doc, or apps on Mobbin that ship the pattern.
3. Can be checked. Playbooks in `mobile-ux` end with a "Verify by" line; keep that format.
4. Doesn't contradict another rule in any skill. `premium-flutter-ui` owns visuals and `mobile-ux` owns flows and behavior.

## Where things live

| Skill | Entry point | Rules |
|-|-|-|
| premium-flutter-ui | `plugins/premium-flutter-ui/skills/premium-flutter-ui/SKILL.md` | `references/*.md`, evals in `evals/evals.json` |
| mobile-ux | `plugins/mobile-ux/skills/mobile-ux/SKILL.md` | `references/*.md`, evals in `evals/evals.json` |
| flutter-premium-pass | `plugins/flutter-premium-pass/skills/flutter-premium-pass/SKILL.md` | Release decisions and failure checks, evals in `evals/evals.json` |

Keep `SKILL.md` short. Detail goes in `references/`, which the agent loads only when it needs it.

Keep each plugin usable alone. When changing severity rules, compare the decisions in Mobile UX’s `references/audit.md`, Premium Flutter UI’s `references/review-calibration.md` and Flutter Premium Pass’s `SKILL.md`. Check the same examples against each, including a blocked access path, a required test with no result and a clean flow.

## Versions

Each plugin has its own semver version. Bump it in all three places: `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, and `metadata.version` in the skill's `SKILL.md`.

- Patch: wording fixes, broken links.
- Minor: a new rule, playbook, or screen pattern.
- Major: a removed or renamed skill, or a change that reverses existing advice.

## Checks

Run this before opening a pull request:

```bash
python scripts/check_skills.py
```

It checks that manifests parse, versions match, and each `SKILL.md` has valid frontmatter. CI runs the same script plus `claude plugin validate .` and the Agent Skills spec validator.

Run the affected scenarios with and without the skill. Include pass counts and denominators in the pull request. Use the prompts in each skill's `evals/evals.json`. Dart fixtures end in `.dart.txt` because the Claude Directory rejects `.dart` files; drop the `.txt` when copying them into a test project.

Use fresh sessions with the same model, settings and evidence. Hide assertions and expected outputs. For a negative routing prompt (`expected_skill: null`), enable discovery and verify that the skill stays inactive. Force-loading it tests a different question. Shuffle paired answers before independent grading. Record evidence for each pass, misses and unavailable runs separately. Report focused reruns separately from the original run.

## Code of conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).
