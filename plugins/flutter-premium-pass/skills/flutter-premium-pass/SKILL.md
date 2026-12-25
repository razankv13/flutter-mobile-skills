---
name: flutter-premium-pass
description: "Use after implementing a Flutter screen, feature, flow change or redesign, or for a final pass, pre-ship review or release verdict. Not for visual-only polish."
license: MIT
metadata:
  author: Raza Abbas
  version: "2.2.0"
  tags: "flutter, mobile, ux, pre-ship, polish"
---

# Flutter Premium Pass

Review the changed Flutter feature before release. Name the scope and required checks up front. On an implementation task, fix in-scope findings and recheck them. On a review, report findings only.

Use `mobile-ux` for flow decisions and `premium-flutter-ui` for visual and implementation detail when available. This pass also works alone.

## Severity and release decisions

- **P0** — Evidence shows a path to lost data or money, an unintended irreversible action, a security or privacy breach, a core task nobody can finish, or a verified release prohibition.
- **P1** — A supported path fails, recovery breaks, or material friction impedes the task. A checkout that works by touch but excludes TalkBack is P1.
- **P2** — Localized friction or polish leaves the task and essential access intact. A harmless difference alone is no finding.

For a release decision on the reviewed scope, **Blocked** takes precedence if any P0 or P1 remains. Otherwise return **Unverified** if any required check lacks evidence, or **Ship** if all required checks passed. P2 alone permits Ship. List missing checks and the evidence needed even when blocked. Missing evidence alone has no severity.

## The pass

**Fresh reviewer.** When this session wrote the change and it touches money, access or stored data, give a subagent the diff, the requirements and this file, and have it run steps 1 to 4 without editing. Leave out your own conclusions. Check each finding against the code before fixing it. In every other case, or without a subagent tool, run the steps yourself. The verdict says which one happened.

### 1. State trace

Before the UI, write one row per path the change can take: `path | evidence (file:line or supplied step) | gap`. Cover the ones that apply:

- Entitlement: what a paid user and a free user each get, read from the entitlement source.
- Async failure: error, timeout and cancellation of every awaited call.
- Races: a repeated tap, and responses that arrive out of order.
- Disposal: state, controllers or `context` used after the screen is gone.

### 2. Core-flow walk: three questions per step

For every user action in the changed flow:

| Question | Fails when | Flutter fix |
|-|-|-|
| What just happened? | No perceivable feedback, unexplained wait or silent rejection | Show immediate state changes directly. For delayed work use a stable busy state, then show the confirmed outcome or recovery. |
| Can I take it back? | No way to reverse a reversible action or confirm an irreversible one | Direct reversal or an accessible Undo action for reversible changes. Confirm irreversible actions before committing. |
| What do I do next? | The task stalls without a way forward or out | Provide the relevant next action or a clear way to finish. |

### 3. Consistency census: same situation, same pattern

Find every entry point (grep the code when you have it) that can reach the situation the feature creates: limit hit, upgrade, error, empty, permission denied, offline. Write one row per situation:

`situation | entry points (file:line) | what each one shows now | shared behavior and justified differences`

Compare facts, eligibility and recovery options. Share logic when it prevents drift. A compact banner and a detailed sheet can use different wording and widgets. Rate any mismatch by its effect on the user.

For suspected visual drift, trace each production caller through the active breakpoint, widget variant and resolved theme or local override. Compare equivalent states. Cite a binding rule or a contradiction visible to the same user. A search match in a preview or a different token name proves neither. Use renders or user evidence to judge hierarchy, density or discoverability. If evidence is missing, record the open check without assigning severity. Continue reporting independently proven functional and accessibility defects.

For confirmed drift, name the owning widget and exact token or variant when applicable. Give the smallest fix and a regression check covering both the affected state and any intentional exception.

Read counts and scope from the entitlement source. Include the reset date only when applicable and known. A lifetime limit has no reset. Verify the same facts and ways forward at every entry point.

### 4. Break pass: fail it on purpose

Record each case as **Pass** or **Fail** with evidence, **Unverified** with the missing check and reason, or **N/A** with the reason. Separate observed results from tests that are merely written or proposed. A mock cannot verify a required store interaction.

- Offline before and during a request. Distinguish cached reads, online-only drafts and durable queued writes. Verify actual persistence before promising sync.
- Server or service error, and a timeout or slow response (over 3 s)
- Purchase or payment declined, cancelled, or pending
- User cancels a system sheet (share, file picker, permission)
- Double tap or repeated submit
- App backgrounded or screen popped mid-action
- Streaks, levels or recaps: earned progress survives a missed day, and every number and deadline shown is real
- Each list shown empty three ways: first run (teach, and point to the main action when the user can fill the list), no results (say so, suggest a fix, give a way out), and filtered to nothing (offer to clear the filter)

Explain what happened, what is known about affected money or data, and the next safe action. A timeout after sending a write leaves the outcome unknown. Reconcile with the authoritative state or existing idempotency mechanism before resubmission. Test delayed completion and repeated taps. Never promise an unconfirmed refund, save or absence of a charge.

For changed UI, check narrow layouts, large text, contrast, focus, semantic actions, screen-reader traversal and reduced motion as applicable. For a redesign, inspect representative renders and recheck after fixes. A semantics test alone cannot verify device announcements. Require physical-device profile evidence for smoothness claims. Keep checks proportional to the changed surface.

## Output

1. **Feature verdict** — Blocked, Unverified or Ship, with P0 and P1 counts, any missing required evidence, and "fresh reviewer" or "self-review".
2. **Findings** — P0/P1/P2 with file and line or supplied step, observed behavior, harm and minimal fix. Include exact replacement text for copy defects.
3. **State trace** from step 1.
4. **Consistency table** from step 3.
5. **Break-pass checklist** from step 4, with every case marked.
6. **Verification** — Distinguish executed checks from follow-ups. For changes, test new states and exercise relevant device paths. For network operations, disconnect mid-flow using an available device or controlled fault injection. Record what each check proves.

## Quick UI smells to note in passing

Send visual fixes to `premium-flutter-ui`. Treat these as prompts for inspection. Report a defect only with evidence of harm:

- A screen doing two jobs; move the second job to its own page, or to a bottom sheet if the user must keep context.
- Cards nested in cards, which stacks padding on padding.
- Tap targets under 44 pt (iOS) or 48 dp (Android); more than 5 bottom-nav items.
- A section scrolling both ways; pick one direction per section.
- Glass or blur behind text without a contrast check.
