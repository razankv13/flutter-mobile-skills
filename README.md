# Flutter Mobile Skills

Agent skills that help Claude Code, Codex, and other coding agents build mobile apps that look finished and behave the way iOS and Android users expect.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Validate](https://github.com/razankv13/flutter-mobile-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/razankv13/flutter-mobile-skills/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/razankv13/flutter-mobile-skills)](https://github.com/razankv13/flutter-mobile-skills/releases)
[![skills.sh](https://skills.sh/b/razankv13/flutter-mobile-skills)](https://skills.sh/razankv13/flutter-mobile-skills)

## Skills

| Skill | What it covers | Try asking |
|-|-|-|
| [premium-flutter-ui](plugins/premium-flutter-ui/skills/premium-flutter-ui/SKILL.md) | Flutter screens and components for iOS and Android: `ThemeData` and `ThemeExtension` tokens, Material 3, motion, accessibility, text scale and RTL, dark mode, edge-to-edge, and critique of generic "AI-looking" UI. | "Review this Flutter screen for accessibility and polish." |
| [mobile-ux](plugins/mobile-ux/skills/mobile-ux/SKILL.md) | How the app behaves: onboarding, sign-in and recovery, navigation and back, forms, permissions, notifications, paywalls, errors and offline, account deletion, AI features, and friction audits. | "Where should the paywall go in my app?" |
| [flutter-premium-pass](plugins/flutter-premium-pass/skills/flutter-premium-pass/SKILL.md) | Pre-ship pass on a working Flutter feature: what happened / undo / next on every action, one pattern per situation across entry points, failure states broken on purpose, a two-moment delight budget, and ethical progression. | "Do a premium pass on this feature before I ship." |

The first two skills split the work. `premium-flutter-ui` decides how a screen looks and is built. `mobile-ux` decides what the flow does. Each one hands off to the other when a question crosses the line. `flutter-premium-pass` runs last, on a working feature before ship, and uses rules from both.

## Install

With the [skills CLI](https://skills.sh) (works with Claude Code, Codex, Cursor, and other agents):

```bash
npx skills add razankv13/flutter-mobile-skills
```

As a Claude Code plugin:

```
/plugin marketplace add razankv13/flutter-mobile-skills
/plugin install premium-flutter-ui@flutter-mobile-skills
/plugin install mobile-ux@flutter-mobile-skills
/plugin install flutter-premium-pass@flutter-mobile-skills
```

As a Codex plugin:

```bash
codex plugin marketplace add razankv13/flutter-mobile-skills
codex plugin add premium-flutter-ui@flutter-mobile-skills
codex plugin add mobile-ux@flutter-mobile-skills
codex plugin add flutter-premium-pass@flutter-mobile-skills
```

By hand, for any agent that reads `SKILL.md`:

```bash
git clone --depth 1 https://github.com/razankv13/flutter-mobile-skills.git
cp -r flutter-mobile-skills/plugins/*/skills/* ~/.claude/skills/   # Claude Code
cp -r flutter-mobile-skills/plugins/*/skills/* ~/.agents/skills/   # Codex and others
```

Restart the agent after installing. The skills load on their own when a request matches, or you can ask for one by name.

## Usage

Ask in plain language. Some prompts that trigger each skill:

```text
Design a polished Flutter settings screen.
Migrate this theme to Material 3 tokens.
Audit this onboarding flow for friction.
Design the account deletion flow.
```

A UI request returns Flutter code built on your theme tokens, plus a short review against the skill's craft rubric. A UX request returns a flow or an audit where every finding names the fix and a "Verify by" step you can run.

## How the skills are built

- Rules are concrete. They name the widget, API, or screen they apply to, such as `MediaQuery.paddingOf(context).bottom` for list insets or `PopScope` for unsaved changes.
- Rules cite evidence: App Store and Play guidelines, Flutter docs, and shipping apps catalogued on Mobbin.
- `SKILL.md` stays short, and detail lives in `references/`, so the agent only loads what the request needs.
- CI checks every change against the [Agent Skills spec](https://agentskills.io/specification) and validates the plugin manifests.

## Evals

`mobile-ux` ships 10 test prompts and 61 pass/fail checks in [`evals/evals.json`](plugins/mobile-ux/skills/mobile-ux/evals/evals.json). The last full run covered the first 5 prompts and their 30 checks: a consult, a flow design, an audit, a mixed UX and UI request, and an audit with no artifact.

| Config | Pass rate |
|-|-|
| With skill | 100% (30/30) |
| Without skill | 47% |

One run per prompt on Claude Sonnet 5, graded by a separate model. Treat it as a regression check, not a benchmark.

## Contributing

Bug reports and rule proposals are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for what makes a good rule and how versions work.

## License

[MIT](LICENSE) © 2026 Raza Abbas
