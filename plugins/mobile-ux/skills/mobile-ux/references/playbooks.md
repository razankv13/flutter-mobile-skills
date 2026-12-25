# Flow Playbooks

Per-flow defaults with verification steps. Apply patterns when the product and evidence support them; retain accessibility, truthful feedback, and data-preservation requirements. Each playbook ends with "Verify by": run applicable checks or mark them Not verified with the missing evidence. Numeric budgets here (destination count, depth, tap counts, list length) are heuristics for spotting friction, not measured thresholds: a flow over budget earns a finding only when the extra steps cause observed or likely harm.

More playbooks — sign-in/recovery, session expiry, lists/feeds, app updates, rating prompts, platform consent prompts, screen size/rotation, localization, assistive tech, experiments — live in `playbooks-lifecycle.md`.

`(Mobbin: …)` names the shipping apps where a rule's pattern was observed (links in `mobbin-evidence.md`). Mobbin's catalog is iOS; every rule applies to Android too, using the Android equivalent the rule names.

## Contents

- Onboarding / First Run
- Lifecycle-Adaptive Home
- Empty States
- Search
- Errors and Recovery
- Undo & Confirmation
- Forms and Input
- Decision & Commit Screens
- Post-Action Status & Tracking
- Permissions
- Interruption and Resume
- Navigation & Information Architecture
- Platform Back Behavior & Entry Points
- Notifications & Re-Engagement
- Paywall & Upgrade Placement
- Settings & Account
- Data Export, Deletion & Leaving
- Sharing & Invites
- Multi-Device & Sync
- AI Features

## Onboarding / First Run

- Define the "aha" action (first real value) and count steps to it. Remove unnecessary steps before value; measure abandonment rather than assuming every step causes it.
- Let users experience value before requiring an account when the service permits it. Offer creation only when useful and preservable; require identity earlier when necessary and explain why. Frame signup as saving progress only when that is what it does.
- Show progress based on actual completed steps; start at 0% when none are complete.
- Ask only for data you use immediately. Everything else can wait for context.
- Personalization questions state in one line what the answer changes ("We'll recommend items that match") (Mobbin: Life Reset, UNIQLO, pliability, LinkedIn). Skip is offered when the answer only tailors content (Mobbin: UNIQLO, pliability, Insight Timer, LinkedIn) and absent when the service cannot run without it, such as an application or booking intake (Mobbin: Neo Financial, Fresha, Life Reset). How each question advances: Forms and Input, choice screens.
- Onboarding content retires. Once the user has completed the aha action a few times, the entry screen stops showing setup prompts and hands over to the stage-appropriate home (see Lifecycle-Adaptive Home).
- Verify by: counting taps/screens from launch to first value; checking that signup follows value or has an explained service need to come earlier; checking every question screen has its why-line and offers Skip exactly when the answer is optional; checking new and experienced user states — completed prompts retire, and any different content serves a demonstrated need.

## Lifecycle-Adaptive Home

Adapt home when users at different stages have different demonstrated needs. A stable home is appropriate when their core task stays the same.

- Add only the variants the product needs. Possible examples: new users see one setup action; returning users see today's task; expert users see relevant status. Use existing usage signals when adapting; do not add tracking or a stage model solely to satisfy this pattern.
- Personalized content only where the data exists — never fabricate "your stats" for a user who has none; show the path to earning them instead.
- Stage transitions are silent; the user never sees a "you are now a power user" moment or loses a control they relied on.
- Verify by: checking each supported user state — completed onboarding stays retired, primary actions remain findable, and any adaptation addresses a stated need. A shared home can pass.

## Empty States

- State what belongs here and why it's useful. On first use, offer the one action that helps fill it, when the user can.
- A caught-up or informational state ("All caught up", an inbox only other people can fill) can end without an action. A zero-result or filtered view always offers a way back (see Search).
- First-use wording: the title frames the missing thing as content still to come ("No activities yet", "Hidden restaurants will appear here") (Mobbin: komoot, timespent, Lex, Zomato), and the action is usually a verb plus the title's noun ("Add activity", "Add accounts") (Mobbin: timespent, komoot, Origin). An action that leads to the content also works ("Go to feed") (Mobbin: Lex, Zomato).
- Where honest, seed with a sample or template so the first interaction is "edit" rather than "create from nothing."
- Verify by: checking that every list/collection screen has a designed empty case; each first-use case the user can fill has one primary action, and each zero-result or filtered case has a way back.

## Search

Tapping search is a moment of intent, often without a precise query. A blank screen puts all the work on the user.

- Offer useful pre-query guidance: removable recents, browse, or suggestions when appropriate data exists. For private or exact-identifier search, a clear input hint can be enough; do not expose sensitive history or invent popularity.
- Suggestions are passive: a user who knows what they want types and ignores them; an unsure user gets a starting point.
- No-results state offers recovery — spelling alternatives, broader category, clear filters — not a dead end.
- Preserve query and filters through back, error, and resume when appropriate; sensitive searches follow the product's privacy and retention rules.
- Verify by: opening search with empty history, with history, and with a zero-hit query; none is blank and each has a next action.

## Errors and Recovery

- Every error message answers: what happened, why (if knowable), what is known or still uncertain about affected data or money, what the user can do now. Blame the system, not the user. "Something went wrong" with no action fails all four.
- Preserve user input across every failure.
- Offer retry in place: the error replaces only the region whose data failed, while the tab bar, filters, and already-loaded content stay usable (Mobbin: Fresha, Noom, HYPE, Sesame). A full-screen error the user must back out of is a dead end.
- Distinguish offline from service failure. Label stale read-only content. For online-only saves, preserve the draft, explain the connection requirement and offer to resume after reconnecting. A cache alone cannot queue writes. See [Flutter offline design](https://docs.flutter.dev/app-architecture/design-patterns/offline-first).
- Server or unknown errors add a support route (contact, help link) beside retry, since retrying alone may never succeed (Mobbin: Lloyds Mobile Banking, Noom, KOHO). A failed offline read can offer Try again. For uncertain writes, reconcile first.
- Duplicate submits: a submit is idempotent or blocked while pending; a second tap never creates a second order, message, or charge.
- Timeouts: the outcome is unknown, not failed. Reconcile (check server state) before offering retry, and say "checking" rather than "failed".
- Partial success: in a batch (upload 10 photos, send to 5 people) report which items succeeded, keep them, and retry only the failed ones.
- Payment failure: plain-language reason when the processor gives one, retry with the same or another method, order/cart intact, no charge stated until confirmed.
- Verify by: walking each flow with network disabled, forced server errors, and a forced timeout after the server accepted the request; double-tapping every submit; confirming no input loss, no duplicate, a recovery path at each failure point, navigation still usable beside each error, and a support route on server errors.

## Undo & Confirmation

Principle 9 in `SKILL.md` picks the mechanism by what the action destroys, not by its name: archiving a conversation is undone (Mobbin: LinkedIn, Fiverr); archiving a savings goal that removes its balances is confirmed (Mobbin: Copilot).

- A visible direct reversal, such as changing a preference back, can suffice. Otherwise act immediately, then show a message naming the object (with a count when more than one) and the past-tense verb, with one Undo action ("Conversation archived · Undo", "2 conversations archived · Undo") (Mobbin: LinkedIn, Fiverr, Starbucks, Quo, Notion Mail).
- Confirmation: the title is the verb as a question ("Archive goal?"), the body states what is lost and what survives ("History is kept; balances are removed"), and the confirm button repeats the verb (Archive, Delete account) (Mobbin: Copilot, Insight Timer, Orbit, Vestiaire Collective).
- Verify by: listing every destructive action with its mechanism and what it destroys; each undo message names the object and the verb; each confirm button is a verb.

## Forms and Input

- Every field must justify its existence. Treat the effect of extra fields as a hypothesis; split long forms when grouping helps completion and preserves context.
- Pre-fill everything pre-fillable (defaults, device data, prior answers).
- Match the input control to range, precision, frequency, and accessibility. A wheel or slider can suit a small bounded range; a field or stepper can suit precise or repeated entry. One-time use alone does not make a text field a defect; compare the actual effort needed.
- Where real usage clusters on a few values, offer those as one-tap presets ahead of the free-form control; keep the free-form control for the rest.
- CTA copy states the outcome when it is known ("Search 12 available tables", "Add to cart · $3.10"), not the verb alone.
- Validate inline as the user completes each field, not as a wall of errors on submit. Never clear the form on validation failure.
- Support autofill and keep the submit action reachable while the keyboard is up.
- Choice screens (one question per screen: onboarding, surveys, intake): a single-choice preference question advances on tap with no Continue (Mobbin: pliability, BitePal, Insight Timer, Fresha). Apps also ship an explicit Continue for single choice (Mobbin: Neo Financial, Ahead, LinkedIn) and Mobbin shows no deciding signal; use Continue when the answer feeds an application or other consequential record (Neo Financial's residency question). Multi-select enables Continue at the first pick (Mobbin: UNIQLO, Hers, Mindtrip).
- Verify by: counting required fields (challenge each); submitting with each field invalid and confirming input survives; for each numeric control, naming its entry frequency and precision and checking the control matches; on each choice screen, checking the advance mechanism matches its question type.

## Decision & Commit Screens

Product detail, plan selection, booking summary — any screen where the user decides, then commits.

- Information order follows the decision. For a simple purchase, title → relevant trust evidence → cost → action is a useful starting point. Show price and terms before commitment; complex or regulated decisions may need explanation first. Do not invent ratings or require them for products without reviews.
- The commit control shows the total the user is about to pay or commit to ("Add to cart · $6.20"). Choosing quantity/variant and committing happen in one uninterrupted sequence, with the unit stated in the choice ("0.5 kg"); where they sit is the UI skill's call.
- A static title never carries a value a control can change. "Strawberries 1 kg" next to a quantity selector is misleading after the first tap; the title describes the product, the variable lives in the buying area.
- If the decision commonly happens after reading details or browsing related items, the user can commit and still see what they are committing to at any point in the screen, without scrolling back; how that is achieved is the UI skill's call.
- Offer the common choices as one-tap presets derived from real purchase data (with their price each); keep custom entry.
- Remove redundant labels only when meaning stays unambiguous. Keep labels needed to distinguish unit price, total, fees, or quantities, including for screen-reader users.
- Verify by: checking that cost and terms are clear before commitment (zero scrolls is a useful goal for simple purchases); tapping commit — the amount charged matches the accepted total; changing quantity — the title is still true.

## Post-Action Status & Tracking

Order, booking, application, upload, delivery — any state between commit and fulfillment. The user has already paid or decided and now waits in uncertainty; the screen's job is to answer questions before they are asked.

- Prioritize current state, then relevant timing, location, and help. Use a window when timing is uncertain and a timestamp when precision matters. Show a named contact only when one exists and is appropriate; explain unknown timing instead of inventing it.
- Use a step timeline when the process has meaningful stages; use an event log when exact history matters. Summarize items only when full details are not needed for the current task, and keep those details accessible.
- The primary action fits the stage (track, reschedule, contact); cancel/change stays findable but secondary.
- Push updates fire only on state change and land on this screen.
- Verify by: checking that users can identify the current state, relevant timing, and available help; mark unavailable details honestly. Kill and reopen mid-wait — restore the operation and reconcile its current state.

## Permissions

- Never ask on launch. Ask in the moment the feature needs it, after the user initiated the related action ("contextual ask").
- Pre-frame on your own screen before the OS dialog — a declined OS prompt is expensive to reverse. Its headline names what the user will get ("Never miss a sale, restock or order update"), not the permission ("Enable notifications") (Mobbin: Opendoor, Zalando, Ladder, Particle News, Amie, DailyArt).
- A notification pre-frame carries a secondary "Not now" that closes it without firing the OS prompt, keeping the one-time prompt for a later contextual ask (Mobbin: Zalando, Particle News, Ladder, Amie). A Continue-only pre-frame (Mobbin: Opendoor, DailyArt) fits only a feature that is the notification itself, such as a daily reminder.
- iOS protected resources (camera, microphone, location, contacts, calendar, tracking): a screen shown before the system alert has one button, "Continue" or "Next", which opens the alert. It has no "Not now" or close; the user declines on the system alert (Apple Human Interface Guidelines, Privacy).
- Handle denial gracefully: the app must remain usable, with a path to re-enable when the user later wants the feature.
- Verify by: mapping each permission to the user action that triggers it; tapping "Not now" wherever a notification pre-frame offers it and confirming no OS prompt appears; confirming each pre-frame for an iOS protected resource has only the button that opens the alert; confirming app behavior when every permission is denied.

## Interruption and Resume

- Assume every session ends mid-task. Save the user's place and drafts as they go, tied to the signed-in account; restore them there, not to the home screen. Sensitive input follows the product's retention rules.
- The OS can kill a backgrounded app. Keep a reference to each pending operation, check its real outcome when the user returns, and report that. Offer a safe restart when it cannot continue.
- Verify by: killing the app mid-flow and relaunching — the flow resumes or offers to, and a pending write is checked before it is repeated; switching accounts — nothing from the previous account appears.

## Navigation & Information Architecture

- Structure follows user tasks, not org chart or database schema. Group by what users do, not what the system stores.
- Primary destinations: 3–5. More means the model is unclear — consolidate.
- Every screen has an obvious way back and an obvious primary action. If you can't name a screen's single main job, split or cut it.
- Depth budget: core tasks reachable within ~3 levels. Frequent actions must not live behind rare ones.
- Gestures are accelerators, never the only path — every gesture-invokable action needs a discoverable visible equivalent.
- Reachability: name which actions are frequent so the UI skill can place them within one-handed reach; rare actions may cost an extra step, frequent ones may not.
- Preserve navigation state per section (switching tabs and returning keeps your place).
- Verify by: asking of any item "would a first-time user predict it lives here?"; tracing back-behavior from every screen.

## Platform Back Behavior & Entry Points

Back is platform behavior, not a button you draw. Flows that ignore it break on real devices.

Android:

- System Back follows task history. Toolbar Up follows the app hierarchy. For [Android Navigation implicit links](https://developer.android.com/guide/navigation/design/deep-link#implicit-deep-links-and-the-back-stack) without `FLAG_ACTIVITY_NEW_TASK`, Back returns to the calling app and Up opens the parent in your app. With the flag, Navigation builds a stack from nested start destinations. Check custom routers against the actual launch behavior.
- Let the system handle Back at the task root. Avoid loops and forced exits.
- Back never silently discards typed input. Unsaved-work screens intercept back with save/discard, or auto-save as draft.
- Back closes transient surfaces first (sheet, dialog, search overlay), then navigates.

iOS:

- Edge swipe-back is the primary back path; don't block the leading screen edge with drawers, carousels, or full-width horizontal gestures on push-navigation screens.
- Sheets dismiss by swipe-down; if a sheet holds unsaved input, guard dismissal (confirmation or draft), don't just lose it.
- Tapping the active tab again conventionally pops that tab's stack to root — keep it.

Entry without a back stack (applies to both platforms):

- Deep links, notifications, widgets and shortcuts should open the intended content. Provide an in-app route to the parent while respecting the return path above.
- If the linked content is gone (deleted, expired, no permission), show an explanatory fallback with a route into the app — never a raw error or empty screen.
- Verify by: opening a browser link with and without a new task, testing Back and Up on separate launches, opening a notification and a deleted target, and checking that leaving a draft preserves it or requires an explicit discard.

## Notifications & Re-Engagement

A notification is an interruption spent from a limited trust budget. Every send must serve the user's stated interest, not the business's impatience.

- One job per notification: it announces one thing and taps through to exactly that thing — never the home screen.
- Ask for notification permission in context, after the user has done the thing notifications extend (placed an order, followed a topic). On iOS consider provisional authorization (quiet delivery) before asking for full alerts.
- Give per-category controls in-app (orders vs. marketing vs. social), not one master switch. Honor them absolutely.
- Each category row says when it fires ("when someone comments on your list") (Mobbin: Shopify, corner, Polarsteps, ShopBack). Transactional categories (orders, appointments, security) and promotional ones (offers, feature news) sit in separate groups, so turning off every promotional switch leaves transactional ones on (Mobbin: Fresha, ShopBack, Polarsteps, Shopify). When the OS permission is off, this screen follows `playbooks-lifecycle.md` Platform Consent Prompts.
- Batch low-priority events; respect quiet hours; never notify to announce features the user didn't ask about.
- Re-engagement triggers on value events in the user's world (their content received activity, a thing they track changed, a real deadline nears) — not on mere absence. "We miss you" carries no user-side news, so it is likely to read as noise.
- Every re-engagement notification passes the test: would the user thank you for the interruption? If not, don't send.
- Verify by: tapping every notification type — lands on the exact content with a working back path; disabling each category and confirming zero sends from it; disabling all promotional categories and confirming transactional ones still send; checking each template and each category row names a concrete user-side event.

## Paywall & Upgrade Placement

- Place the paywall after a value moment (the first completed "aha" action from Onboarding; finishing setup is not one), at a natural task boundary — never mid-task, and never as the first screen a new user meets (unless the product is paid-only and says so honestly).
- Anchor with the user's own investment: show the things they built, saved, or tracked (contrast + IKEA effect with real data, not marketing claims).
- State free-tier limits up front at the start of use; hitting an undisclosed limit mid-task reads as a bait-and-switch.
- Use the entitlement source for count and scope. Give a reset date only for a known renewal (“3 of 3 exports used · resets 1 Jan”). For lifetime allowances say “5 of 5 lifetime scans used”. Keep facts and options consistent across entry points. Adapt the wording and controls to the space. Offer a useful exit and an upgrade only where available.
- The decline path is visible from the first frame (no delayed close button), one tap, and neutrally worded.
- One ask per success moment: a paywall, rating prompt, or permission request each gets its own boundary, never stacked on the same completion. After decline, the app keeps every promise the free tier made.
- Trial paywalls show a three-step timeline above the purchase action: today (what unlocks) → reminder (a named day before the trial ends) → charge (date and amount) (Mobbin: pillowtalk, Copilot, Stardust). The action names the trial length ("Start 7-day free trial") (Mobbin: Bevel, Stardust, Copilot). The app sends the reminder on the day it named; cancel path per the Hard rules in `SKILL.md`.
- Before purchase, state what the user gets, price, billing period, and renewal terms, and how to cancel (App Store Review Guideline 3.1.2; Google Play Subscriptions policy). The price the user will be charged is the most prominent price.
- Keep Restore purchases near the purchase action and visible without scrolling when space permits. At large text or limited height, keep the entire group reachable by scrolling (Mobbin: Copilot, Stardust, Ahead, Joi, Lifesum); App Store Review Guideline 3.1.1 requires a restore mechanism for restorable purchases. Android: also re-query Play Billing purchases at launch, so a reinstall restores access without a tap.
- Preselect the plan your purchase data shows most buyers choose (Principle 2). Shipping apps split here — annual preselected (Mobbin: Bevel, Ahead, Givingli, Stardust), monthly preselected (Mobbin: Public, Lifesum) — and nothing visible decides between them; without purchase data, list the default as an assumption and test it.
- Verify by: comparing renewing, lifetime and unknown reset cases across entry points without inventing dates, tracing where the paywall appears relative to the value moment; declining and confirming full free-tier function; counting cancel steps vs. subscribe steps; restoring on a fresh install with a paid sandbox account (access returns, no new charge); confirming the trial reminder arrives on the named day.

## Settings & Account

Settings are where users go to fix something that annoyed them; the screen must let them find it fast and trust the change took.

- Group by user intent (notifications, privacy, appearance, account), not by subsystem. Frequent toggles surface at the top; rarely used ones nest. Search once the list exceeds about 20 items.
- Every toggle applies immediately and shows its effect; no separate "Save" for independent switches. Grouped forms (address, profile) save explicitly with dirty-state guard on back.
- Each setting carries its consequence in one line ("Off: order updates arrive by email only"). Destructive or account-wide changes (email, password, plan) confirm identity and confirm the change by the old and new channel.
- Sign-out never silently drops unsynced work; it says what is unsynced or syncs first.
- Verify by: for 5 common complaints ("stop these notifications", "change my email", "delete my account"), count taps from home; each under 4 and findable by search.

## Data Export, Deletion & Leaving

A user leaving must be able to take their data and be sure the deletion happened. This is also a legal and store-policy surface: GDPR, CCPA; App Store Review Guideline 5.1.1(v) (apps with account creation must offer in-app deletion); Google Play's account deletion policy (an in-app path plus a web link that works without reinstalling).

- Export: one action, common format (CSV/JSON/PDF as fits), delivered in-app or by link; progress and completion visible; works for the free tier.
- Delete account: reachable from settings in ≤3 taps, no support ticket, no dark-pattern retention flow. The entry reads "Delete account" and sits last on the Account screen (Mobbin: Vestiaire Collective, Starbucks, Discord). One honest screen states what is deleted, what is retained (legal/billing), and when. Confirm with re-auth, not with typed phrases. Before deletion, check the store subscription. If it renews or still has payments due, say which charges continue, that deleting the account does not cancel it, and link to the store's subscription page. If its status is unknown, tell the user to check it there. Deleting right away stays available (Apple, "Offering account deletion in your app"). On completion the app signs out to its welcome or sign-in screen (Mobbin: Vestiaire Collective, Zomato, Discord).
- Grace period allowed only if stated with its end date and a way to cancel deletion; after it, confirmation by the user's channel.
- Cancel subscription: one plan screen, reached from the Account screen beside Delete account, shows plan name, price, next charge or trial-end date, and a "Cancel <plan>" entry without scrolling (Mobbin: Public, Blue Apron, Lifesum, KOHO, Quizlet). Store-billed plans name the store in that entry ("Cancel on App Store", "Cancel on Google Play") and deep-link to its subscription page (Mobbin: Quizlet, Ahead, Duolingo). Step count per the Hard rules in `SKILL.md`.
- Verify by: running export and delete on a test account end to end; deleting with a renewing, a non-renewing and an unknown-status subscription and seeing the right billing notice and store link first; checking the data is gone from every user-visible surface, the app landed signed out, and the confirmation arrived; opening the plan screen on each platform and reaching the store's cancel page in one tap.

## Sharing & Invites

- Share the thing, not the app: the share target receives the exact content with a link that opens it (or a graceful web fallback), never a store page.
- Use the platform share sheet; own the preview (title, image) and the deep-link landing (see Platform Back Behavior & Entry Points).
- Invite flows show the recipient's state after sending (pending, joined) and never re-invite silently. Contact access is asked in context, with a manual-entry path when declined.
- Recipient side: the invited content is reachable before signup where the service allows; signup framed as "join" to what they were shown.
- Verify by: sharing from every shareable surface and opening each link on a device without the app installed and with it installed; both land on the content.

## Multi-Device & Sync

- State follows the account: a change on one device is visible on another within the sync interval, and the interval is stated where it matters (drafts, progress).
- Conflicts resolve without data loss: last-writer-wins only for trivially reversible fields; for content, keep both versions and let the user choose.
- Only promise background sync when a durable queue supports the operation. Show pending state after local persistence, then reconcile on reconnect. Keep failed edits recoverable. For cached reads or online-only writes follow Errors and Recovery.
- New-device sign-in restores the user to their state, not to onboarding.
- Verify by: checking cached reads and unsent drafts offline. For queued writes, restart before reconnecting and confirm conflicting edits survive. Sign in on a fresh device and confirm the account state returns without repeating completed onboarding.

## AI Features

- AI output is a draft: labeled as generated, editable, and revertible to what the user had before.
- Confirm before AI output triggers any send, charge, booking, or other irreversible action; the confirmation shows exactly what will happen.
- The manual path still works when AI is off, slow, or wrong. Never make the AI result the only way to finish the task.
- Show progress for slow generation and let the user cancel; keep their input when it fails.
- Verify by: editing and reverting a generated result; tracing every AI-triggered irreversible action to a confirmation; finishing the task with AI disabled or erroring.
