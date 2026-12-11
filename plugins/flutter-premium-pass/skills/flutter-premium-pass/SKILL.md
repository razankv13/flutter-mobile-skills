---
name: flutter-premium-pass
description: "Use when a Flutter feature, screen, or flow works and is about to ship, when asked for a final pass, polish pass, pre-ship review, or \"make it feel premium\", or when an app looks fine but feels generic or AI-built."
license: MIT
metadata:
  author: Raza Abbas
  version: "2.0.0"
  tags: "flutter, mobile, ux, pre-ship, polish"
---

# Flutter Premium Pass

Review the changed Flutter feature before release. Name the scope and required checks up front. Review requests produce findings only. Implement fixes only when asked.

Use `mobile-ux` for flow decisions and `premium-flutter-ui` for visual and implementation detail when available. This pass also works alone. Trace entitlement checks for paid and free users, asynchronous failures, races and access to disposed state before reviewing the UI.

## Severity and release decisions

- **P0** — Evidence shows a path to lost data or money, an unintended irreversible action, a security or privacy breach, a core task nobody can finish, or a verified release prohibition.
- **P1** — A supported path fails, recovery breaks, or material friction impedes the task. A checkout that works by touch but excludes TalkBack is P1.
- **P2** — Localized friction or polish leaves the task and essential access intact. A harmless difference alone is no finding.

For a release decision on the reviewed scope, **Blocked** takes precedence if any P0 or P1 remains. Otherwise return **Unverified** if any required check lacks evidence, or **Ship** if all required checks passed. P2 alone permits Ship. List missing checks and the evidence needed even when blocked. Missing evidence alone has no severity.

## The pass

### 1. Core-flow walk: three questions per step

For every user action in the changed flow:

| Question | Fails when | Flutter fix |
|-|-|-|
| What just happened? | No perceivable feedback, unexplained wait or silent rejection | Show immediate state changes directly. For delayed work use a stable busy state, then show the confirmed outcome or recovery. |
| Can I take it back? | No way to reverse a reversible action or confirm an irreversible one | Direct reversal or an accessible Undo action for reversible changes. Confirm irreversible actions before committing. |
| What do I do next? | The task stalls without a way forward or out | Provide the relevant next action or a clear way to finish. |

### 2. Consistency census: same situation, same pattern

Grep every entry point that can reach the situation the feature creates: limit hit, upgrade, error, empty, permission denied, offline. Write one row per situation:

`situation | entry points (file:line) | what each one shows now | shared behavior and justified differences`

Compare facts, eligibility and recovery options. Share logic when it prevents drift. A compact banner and a detailed sheet can use different wording and widgets. Rate any mismatch by its effect on the user.

Read counts and scope from the entitlement source. Include the reset date only when applicable and known. A lifetime limit has no reset. Verify the same facts and ways forward at every entry point.

### 3. Break pass: fail it on purpose

Record each case as **Pass** or **Fail** with evidence, **Unverified** with the missing check and reason, or **N/A** with the reason. Separate observed results from tests that are merely written or proposed. A mock cannot verify a required store interaction.

- Offline before and during a request. Distinguish cached reads, online-only drafts and durable queued writes. Verify actual persistence before promising sync.
- Server or service error, and a timeout or slow response (over 3 s)
- Purchase or payment declined, cancelled, or pending
- User cancels a system sheet (share, file picker, permission)
- Double tap or repeated submit
- App backgrounded or screen popped mid-action
- Each list shown empty three ways: first run (teach and point to the main action), no results (say so, suggest a fix, give a way out), and filtered to nothing (offer to clear the filter)

Explain what happened, what is known about affected money or data, and the next safe action. A timeout after sending a write leaves the outcome unknown. Reconcile with the authoritative state or existing idempotency mechanism before resubmission. Test delayed completion and repeated taps. Never promise an unconfirmed refund, save or absence of a charge.

For changed UI, check narrow layouts, large text, contrast, focus, semantic actions, screen-reader traversal and reduced motion as applicable. For a redesign, inspect representative renders and recheck after fixes. A semantics test alone cannot verify device announcements. Require physical-device profile evidence for smoothness claims. Keep checks proportional to the changed surface.

### 4. Emotional moments: pick two at most

Choose zero to two value moments where feedback helps the user, such as recovery or first success. Honor reduced motion, respect haptic settings and keep essential feedback available without animation.

### 5. Progression and sharing: only if the feature has streaks, levels, stats, or recaps

- One visible progress metric the user cares about, not 20 scattered badges.
- Preserve earned progress and allow recovery after missed days.
- Show a next step when the user has an ongoing goal. Let a completed task end.
- Mostly predictable rewards with occasional real surprises.
- Offer sharing only when it serves the user. Preview exactly what will be shared and require an explicit choice.

Apply the Ethical Guardrails in `mobile-ux` when installed. Always respect refusal and earned progress. Never fabricate results or use fake deadlines or punishing loss screens.

## Output

1. **Feature verdict** — Blocked, Unverified or Ship, with P0 and P1 counts and any missing required evidence.
2. **Findings** — P0/P1/P2 with file and line or supplied step, observed behavior, harm and minimal fix. Include exact replacement text for copy defects.
3. **Consistency table** from step 2.
4. **Break-pass checklist** from step 3, with every case marked.
5. **Emotional moments** chosen, or "none needed" with the reason.
6. **Verification** — Distinguish executed checks from follow-ups. For changes, test new states and exercise relevant device paths. For network operations, disconnect mid-flow using an available device or controlled fault injection. Record what each check proves.

## Quick UI smells to note in passing

Send visual fixes to `premium-flutter-ui`. Treat these as prompts for inspection. Report a defect only with evidence of harm:

- A screen doing two jobs; move the second job to its own page, or to a bottom sheet if the user must keep context.
- Cards nested in cards, which stacks padding on padding.
- Tap targets under 44 pt (iOS) or 48 dp (Android); more than 5 bottom-nav items.
- A section scrolling both ways; pick one direction per section.
- Glass or blur behind text without a contrast check.
