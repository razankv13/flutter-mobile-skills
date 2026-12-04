---
name: flutter-premium-pass
description: "Use when a Flutter feature, screen, or flow works and is about to ship, when asked for a final pass, polish pass, pre-ship review, or \"make it feel premium\", or when an app looks fine but feels generic or AI-built."
license: MIT
metadata:
  author: Raza Abbas
  version: "1.0.0"
  tags: "flutter, mobile, ux, pre-ship, polish"
---

# Flutter Premium Pass

AI-built screens look right but leave out the unglamorous parts: telling the user what happened, letting them undo, and recovering from failure. They also drift apart, so screen 80 stops matching screen 1. Users judge quality on exactly these things and rarely say so out loud. This pass covers that layer. Run it after the code works and before ship, in the order below.

Routing: flow rules live in `mobile-ux` (≥1.3.0 also holds the limit-copy, failure-message, consistency, and progression rules used below); visual and token rules live in `premium-flutter-ui` (≥1.3.0 holds the delight budget). This skill is the pre-ship order of work on Flutter code; the rules are repeated here in one line each so the pass works on older plugin versions. Before step 1, read the logic for correctness bugs: entitlement and paywall checks (do paying users bypass the limit?), unawaited futures, races, `context.mounted` after `await`. Put them in the same P0/P1/P2 list; a wrong entitlement check is P0.

## The pass

### 1. Core-flow walk: three questions per step

For every user action in the changed flow:

| Question | Fails when | Flutter fix |
|-|-|-|
| What just happened? | No loading state on a wait over ~300 ms, no success signal, or an action ends in "nothing" (an empty result, a rejected input with no partial result) | Busy state on the trigger (keep its size stable), success `SnackBar` or inline confirmation, show partial value instead of nothing |
| Can I take it back? | Reversible action with no undo; irreversible action with no confirm | `SnackBarAction(label: 'Undo')` for reversible actions; a confirm sheet only for irreversible ones |
| What do I do next? | Dead-end sheet or page with text and no action | Every terminal state has one primary action (and a dismiss) |

### 2. Consistency census: same situation, same pattern

Grep every entry point that can reach the situation the feature creates: limit hit, upgrade, error, empty, permission denied, offline. Write one row per situation:

`situation | entry points (file:line) | what each one shows now | the one pattern to use`

Two entry points showing different widgets or copy for the same situation is P1. Fix it with one shared widget or function that both call.

Limit and quota copy always carries the count and the reset date: `3 of 3 exports used · resets 1 Jan`, never `You have reached your limit`. Read the limit from one constant or provider, not from hardcoded numbers.

### 3. Break pass: fail it on purpose

Go through each case that applies to the changed flow. Mark it handled, unhandled (a finding), or N/A with the reason:

- Offline before the action, and offline halfway through it
- Server or service error, and a timeout or slow response (over 3 s)
- Purchase or payment declined, cancelled, or pending
- User cancels a system sheet (share, file picker, permission)
- Double tap or repeated submit
- App backgrounded or screen popped mid-action
- Each list shown empty three ways: first run (teach and point to the main action), no results (say so, suggest a fix, give a way out), and filtered to nothing (offer to clear the filter)

Every failure message states three things: what happened, whether the user's data or money is safe, and one next action (Retry, Contact support, Check balance). `Something went wrong` with no action is P1. Failures that touch money or trust are P0 until they meet that bar. A failure handled well can leave users trusting the app more than if nothing had failed.

### 4. Emotional moments: pick two at most

Name at most two moments in the feature where the user just got value: the first success, a milestone, a recovery after a failure. Spend delight only there, on a haptic (`HapticFeedback.lightImpact`), a short micro-animation, or warmer copy. Skip it when `MediaQuery.disableAnimationsOf(context)` is true. Everywhere else stays plain and fast.

### 5. Progression and sharing: only if the feature has streaks, levels, stats, or recaps

- One visible progress metric the user cares about, not 20 scattered badges.
- Streaks compound into something earned (a tier or an unlock), and the streak-saver is earned too.
- No dead-end "you're done" state; the next level or season is always visible.
- Mostly predictable rewards with occasional real surprises.
- If the app knows something true and flattering about the user, offer it as a share card. When sharing should grow the app, the card is also the invite.

Every mechanic must pass the Ethical Guardrails table in `mobile-ux`. Never fabricate results or personalization the data doesn't support, and never use fake countdowns or punishing loss screens.

## Output

1. **Verdict line:** ship, or not yet with the P0 count.
2. **Findings** sorted P0/P1/P2, each with: `file:line`, what the user sees now, and the fix (exact copy for any text fix).
3. **Consistency table** from step 2.
4. **Break-pass checklist** from step 3, with every case marked.
5. **Emotional moments** chosen, or "none needed" with the reason.
6. **Verify by:** a widget test for each new state, then a simulator run with airplane mode toggled mid-flow.

## Quick UI smells to note in passing

Send visual fixes to `premium-flutter-ui`. Flag these when you see them:

- A screen doing two jobs; move the second job to its own page, or to a bottom sheet if the user must keep context.
- Cards nested in cards, which stacks padding on padding.
- Tap targets under 44 pt (iOS) or 48 dp (Android); more than 5 bottom-nav items.
- A section scrolling both ways; pick one direction per section.
- Glass or blur behind text without a contrast check.
