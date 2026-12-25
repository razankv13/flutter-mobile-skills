# Flutter Mobile Skills

Agent skills that help Claude Code, Codex, and other coding agents build mobile apps that look finished and behave the way iOS and Android users expect.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Validate](https://github.com/razankv13/flutter-mobile-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/razankv13/flutter-mobile-skills/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/razankv13/flutter-mobile-skills)](https://github.com/razankv13/flutter-mobile-skills/releases)
[![skills.sh](https://skills.sh/b/razankv13/flutter-mobile-skills)](https://skills.sh/razankv13/flutter-mobile-skills)

## Skills

| Skill | What it covers | Try asking |
|-|-|-|
| <img src="plugins/premium-flutter-ui/assets/icon.png" width="36" height="36" alt=""> [premium-flutter-ui](plugins/premium-flutter-ui/skills/premium-flutter-ui/SKILL.md) | Flutter screens and components for iOS and Android: `ThemeData` and `ThemeExtension` tokens, Material 3, motion, accessibility, text scale and RTL, dark mode, edge-to-edge, and critique of generic "AI-looking" UI. | "Review this Flutter screen for accessibility and polish." |
| <img src="plugins/mobile-ux/assets/icon.png" width="36" height="36" alt=""> [mobile-ux](plugins/mobile-ux/skills/mobile-ux/SKILL.md) | How the app behaves: onboarding, sign-in and recovery, navigation and back, forms, permissions, notifications, paywalls, errors and offline, account deletion, AI features, and friction audits. | "Where should the paywall go in my app?" |
| <img src="plugins/flutter-premium-pass/assets/icon.png" width="36" height="36" alt=""> [flutter-premium-pass](plugins/flutter-premium-pass/skills/flutter-premium-pass/SKILL.md) | Pre-ship pass on a working Flutter feature: what happened / undo / next on every action, consistent outcomes across entry points, failure states broken on purpose, and a fresh reviewer when the same session built a change to money, access or stored data. | "Do a premium pass on this feature before I ship." |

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

## Release decisions in version 2

Ask for a verdict on a specific feature. All three skills use the same order of precedence.

| Verdict | Evidence |
|-|-|
| Blocked | An open P0 or P1 remains. A checkout that excludes TalkBack blocks release even when touch works. |
| Unverified | No known blocker, but a required check is missing. Name the missing evidence. |
| Ship | All required checks passed. Minor P2 findings can remain. |

The verdict covers the reviewed scope only. Version 2 allows context-specific wording, respects the actual offline and navigation contracts, and requires inspection of rendered redesigns. Verify a corrected layout again at the failing size.

## How the skills are built

- Rules are concrete. They name the widget, API, or screen they apply to, such as `MediaQuery.paddingOf(context).bottom` for list insets or `PopScope` for unsaved changes.
- Rules cite evidence: App Store and Play guidelines, Flutter docs, and shipping apps catalogued on Mobbin.
- `SKILL.md` stays short, and detail lives in `references/`, so the agent only loads what the request needs.
- CI checks every change against the [Agent Skills spec](https://agentskills.io/specification) and validates the plugin manifests.

## Evals

### Version 2.2 comparison

Version 2.1 text against version 2.2 text on Claude Opus, high effort, in fresh sessions with the skills discoverable. A separate session graded each reply.

| Prompts | Runs each | 2.1 | 2.2 |
|-|-|-|-|
| New build and paywall cases (Mobile UX 13, Premium Flutter UI 10, Flutter Premium Pass 10 and 11) | 3 | 63/72 | 72/72 |
| Eight existing cases that had misses | 3 | 109/138 | 111/138 |
| Premium Flutter UI 5 and 8 | 5 | 28/35 | 33/35 |

The new-case gain comes from replies naming the rules they read and saying who reviewed the change. Version 2.1 already passed the behavior checks in those cases.

### Version 2 development run

One paired run per prompt on Claude Opus 5.5, high effort. Each answer used a fresh session with automatic discovery disabled. The guided session received the skill instructions and relevant references. A separate session of the same model graded shuffled pairs against hidden criteria. Counts measure adherence to the rubric, including its presentation and attribution requirements. They do not predict production outcomes.

| Suite | Prompts | With guidance | Without guidance |
|-|-|-|-|
| [Mobile UX](plugins/mobile-ux/skills/mobile-ux/evals/evals.json) | 13 | 67/70 | 43/70 |
| [Premium Flutter UI](plugins/premium-flutter-ui/skills/premium-flutter-ui/evals/evals.json) | 9 | 32/36 | 16/36 |
| [Flutter Premium Pass](plugins/flutter-premium-pass/skills/flutter-premium-pass/evals/evals.json) | 5 | 11/11 | 9/11 |
| Combined reviews of two private Flutter features | 2 | 7/8 | 5/8 |
| Total | 29 | 117/125 | 73/125 |

These are the first results before targeted follow-up edits. Forcing Mobile UX on a styling-only prompt caused two misses. In a separate discovery check the plugin was available, stayed inactive and the answer met both criteria. The other UX miss involved a split sign-in entry. UI misses concerned source attribution and empty-state layout. The combined review missed an existing accessibility safeguard. The private fixtures are excluded from the repository.

Follow-up checks are separate. A revised sign-in audit passed 7/7. The checkout review cited the billing rule but lost a point under the original rubric for allowing scrolling on short screens (4/5). The question screen passed 4/4 and the inbox review passed 3/5. The current checkout criterion permits accessible scrolling when the controls cannot fit. The first-run scores above retain the original grading.

### Earlier Mobile UX run

The earlier run covered the first five prompts and their 30 checks. It included a consult, a flow design, an audit, a mixed UX and UI request and an audit with no artifact.

| Config | Pass rate |
|-|-|
| With skill | 100% (30/30) |
| Without skill | 47% |

One run per prompt on Claude Sonnet 5, graded by a separate model. Treat it as a regression check, not a benchmark.

## Contributing

Bug reports and rule proposals are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for what makes a good rule and how versions work.

## License

[MIT](LICENSE) © 2026 Raza Abbas
