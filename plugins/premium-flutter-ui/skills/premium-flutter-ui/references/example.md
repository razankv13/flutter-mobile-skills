# Reference Example: Token Layer, Branded Button, Widget Tests

Two Dart files kept as Markdown so the skill ships as text only. To run them, copy each block into a disposable Flutter project under `test/`, using the file name in its heading. Setup and commands: `flutter-delivery-contract.md` Validation.

## Contents

- `example.dart`
- `example_test.dart`

## `example.dart`

```dart
// Reference implementation: the smallest useful token layer + one branded
// component built on it. Adapt names and values to the target product —
// never paste the palette as-is (that would recreate the generic-default
// problem this skill exists to prevent).
//
// Shows, in order:
//   1. A ThemeExtension holding non-Material product tokens (with lerp,
//      so theme changes animate).
//   2. A context extension so call sites read `context.tokens.spacingMd`,
//      not `Theme.of(context).extension<AppTokens>()!`.
//   3. Wiring tokens into ThemeData for light and dark from one brand
//      direction.
//   4. One branded button with loading / disabled / pressed / focused states,
//      keyboard-activatable, styled through tokens — zero raw
//      literals at the call site.

import 'package:flutter/material.dart';

import 'dart:ui' show lerpDouble;

import 'package:flutter/foundation.dart' show lerpDuration;

// ---------------------------------------------------------------------------
// 1. Token layer. Everything non-Material lives here: brand radii, spacing,
// motion. Keep only tokens this component uses; add shared product tokens
// when another implemented control needs them.
// ---------------------------------------------------------------------------
@immutable
class AppTokens extends ThemeExtension<AppTokens> {
  const AppTokens({
    required this.spacingSm,
    required this.spacingMd,
    required this.spacingLg,
    required this.radiusControl,
    required this.pressDuration,
  });

  final double spacingSm;
  final double spacingMd;
  final double spacingLg;
  final double radiusControl; // buttons, fields
  final Duration pressDuration; // micro-interaction, ~100-200ms

  // Geometry and press timing stay consistent across brightness modes.
  // ColorScheme owns this component's light/dark colors below.
  static const light = AppTokens(
    spacingSm: 8,
    spacingMd: 16,
    spacingLg: 24,
    radiusControl: 10,
    pressDuration: Duration(milliseconds: 120),
  );

  static const dark = light;

  @override
  AppTokens copyWith({
    double? spacingSm,
    double? spacingMd,
    double? spacingLg,
    double? radiusControl,
    Duration? pressDuration,
  }) => AppTokens(
    spacingSm: spacingSm ?? this.spacingSm,
    spacingMd: spacingMd ?? this.spacingMd,
    spacingLg: spacingLg ?? this.spacingLg,
    radiusControl: radiusControl ?? this.radiusControl,
    pressDuration: pressDuration ?? this.pressDuration,
  );

  @override
  AppTokens lerp(AppTokens? other, double t) {
    if (other == null) return this;
    return AppTokens(
      spacingSm: lerpDouble(spacingSm, other.spacingSm, t)!,
      spacingMd: lerpDouble(spacingMd, other.spacingMd, t)!,
      spacingLg: lerpDouble(spacingLg, other.spacingLg, t)!,
      radiusControl: lerpDouble(radiusControl, other.radiusControl, t)!,
      pressDuration: lerpDuration(pressDuration, other.pressDuration, t),
    );
  }
}

// ---------------------------------------------------------------------------
// 2. Access sugar. Call sites should read like design vocabulary.
// ---------------------------------------------------------------------------
extension AppTokensX on BuildContext {
  AppTokens get tokens => Theme.of(this).extension<AppTokens>()!;
  ColorScheme get colorScheme => Theme.of(this).colorScheme;
}

// ---------------------------------------------------------------------------
// 3. Theme wiring. Seed gives harmony; overriding primary keeps the exact
// brand color instead of the seed's tonal drift. Choose the seed from
// the product brief; purple is valid when it is the intended brand.
// ---------------------------------------------------------------------------
ThemeData buildTheme(Brightness brightness) {
  const brand = Color(0xFF0E5A4A); // the product's actual brand color
  final scheme = ColorScheme.fromSeed(
    seedColor: brand,
    brightness: brightness,
  ).copyWith(primary: brightness == Brightness.light ? brand : null);

  return ThemeData(
    useMaterial3: true,
    colorScheme: scheme,
    extensions: [
      brightness == Brightness.light ? AppTokens.light : AppTokens.dark,
    ],
  );
}

// ---------------------------------------------------------------------------
// 4. A branded FilledButton retains framework semantics and input behavior.
// Localize both labels at the call site. Keep the visible label unchanged while
// busy; the reserved progress slot prevents idle/busy layout shifts.
// Busy disables the button, which drops keyboard focus. Restore it afterwards only
// when nothing else in the scope holds focus, so a field is never interrupted.
// ---------------------------------------------------------------------------
class BrandButton extends StatefulWidget {
  const BrandButton({
    super.key,
    required this.label,
    required this.busyLabel,
    required this.onPressed,
    this.busy = false,
  });

  final String label;
  final String busyLabel;
  final VoidCallback? onPressed;
  final bool busy;

  @override
  State<BrandButton> createState() => _BrandButtonState();
}

class _BrandButtonState extends State<BrandButton> {
  final _focusNode = FocusNode();

  bool _restoreFocus = false;

  @override
  void didUpdateWidget(BrandButton oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.busy == widget.busy) return;
    if (widget.busy) {
      _restoreFocus = _focusNode.hasPrimaryFocus;
      return;
    }
    if (!_restoreFocus) return;
    _restoreFocus = false;
    // The button can take focus only after this frame enables it.
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted || ModalRoute.isCurrentOf(context) == false) return;
      FocusManager.instance.applyFocusChangesIfNeeded();
      if (FocusScope.of(context).hasPrimaryFocus) _focusNode.requestFocus();
    });
  }

  @override
  void dispose() {
    _focusNode.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final busy = widget.busy;
    final t = context.tokens;
    final scheme = context.colorScheme;
    final reducedMotion = MediaQuery.disableAnimationsOf(context);
    // Use the medium spacing token for the progress glyph's size in this example.
    final progressSize = t.spacingMd;
    // The 48px minimum is the accessibility floor; 2px focus/progress strokes
    // are fixed affordance widths for this sample, not new brand tokens.
    return FilledButton(
      focusNode: _focusNode,
      onPressed: busy ? null : widget.onPressed,
      style:
          FilledButton.styleFrom(
            backgroundColor: scheme.primary,
            foregroundColor: scheme.onPrimary,
            disabledBackgroundColor: busy ? scheme.primary : null,
            disabledForegroundColor: busy ? scheme.onPrimary : null,
            minimumSize: const Size(48, 48),
            visualDensity: VisualDensity.standard,
            padding: EdgeInsets.symmetric(
              horizontal: t.spacingLg,
              vertical: t.spacingSm,
            ),
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(t.radiusControl),
            ),
            animationDuration: reducedMotion ? Duration.zero : t.pressDuration,
            splashFactory: reducedMotion ? NoSplash.splashFactory : null,
          ).copyWith(
            side: WidgetStateProperty.resolveWith(
              (states) => BorderSide(
                color: states.contains(WidgetState.focused)
                    ? scheme.onSurface
                    : Colors.transparent,
                width: 2,
                strokeAlign: BorderSide.strokeAlignOutside,
              ),
            ),
          ),
      // Exclude only child content. FilledButton owns the button role, enabled
      // state and tap action outside this node; replacing them would lose access.
      child: Semantics(
        label: widget.label,
        value: busy ? widget.busyLabel : null,
        excludeSemantics: true,
        child: Stack(
          alignment: Alignment.center,
          children: [
            Padding(
              padding: EdgeInsets.symmetric(
                horizontal: progressSize + t.spacingSm,
              ),
              child: Text(widget.label, textAlign: TextAlign.center),
            ),
            if (busy)
              PositionedDirectional(
                start: 0,
                child: SizedBox.square(
                  dimension: progressSize,
                  child: reducedMotion
                      ? Icon(Icons.hourglass_empty, size: progressSize)
                      : CircularProgressIndicator(
                          strokeWidth: 2,
                          color: scheme.onPrimary,
                        ),
                ),
              ),
          ],
        ),
      ),
    );
  }
}
```

## `example_test.dart`

```dart
// Keep beside example.dart in a scratch Flutter project's test/ directory.
// Run: flutter analyze && flutter test test/example_test.dart
// Optional goldens (inspect new images before accepting them):
// flutter test --dart-define=RUN_GOLDENS=true --update-goldens test/example_test.dart
// flutter test --dart-define=RUN_GOLDENS=true test/example_test.dart
// Default widget-test fonts are Ahem blocks: useful for geometry, not typography.
// Load the project's bundled fonts before goldens when judging actual text.
// Pin Flutter and the host OS for golden comparisons. Copy only tests relevant
// to the changed behavior; these tests do not replace native screen-reader QA.
import 'dart:ui' show SemanticsAction, SemanticsActionEvent, Tristate;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

// EDIT FIRST when adopting: replace with your project's component import.
import 'example.dart';

const _label = 'Add to cart · \$3.10';
const _busyLabel = 'Adding to cart';
BrandButton _button({bool busy = false, VoidCallback? onPressed}) =>
    BrandButton(
      label: _label,
      busyLabel: _busyLabel,
      busy: busy,
      onPressed: onPressed,
    );

Widget _harness(
  Widget child, {
  Brightness brightness = Brightness.light,
  double textScale = 1,
  bool reducedMotion = false,
  TextDirection direction = TextDirection.ltr,
}) => MaterialApp(
  debugShowCheckedModeBanner: false,
  theme: buildTheme(brightness),
  home: Builder(
    builder: (context) => MediaQuery(
      data: MediaQuery.of(context).copyWith(
        textScaler: TextScaler.linear(textScale),
        disableAnimations: reducedMotion,
      ),
      child: Directionality(
        textDirection: direction,
        child: Scaffold(
          body: Center(
            child: Padding(padding: const EdgeInsets.all(16), child: child),
          ),
        ),
      ),
    ),
  ),
);

void _narrowPhone(WidgetTester tester) {
  tester.view.physicalSize = const Size(640, 1136);
  tester.view.devicePixelRatio = 2;
  addTearDown(tester.view.reset);
}

void main() {
  if (const bool.fromEnvironment('RUN_GOLDENS')) {
    for (final brightness in Brightness.values) {
      for (final state in ['idle', 'busy', 'disabled']) {
        testWidgets('golden: $state (${brightness.name})', (tester) async {
          _narrowPhone(tester);
          await tester.pumpWidget(
            _harness(
              _button(
                busy: state == 'busy',
                onPressed: state == 'disabled' ? null : () {},
              ),
              brightness: brightness,
            ),
          );
          await tester.pump(const Duration(milliseconds: 200));
          await expectLater(
            find.byType(BrandButton),
            matchesGoldenFile(
              'goldens/brand_button_${state}_${brightness.name}.png',
            ),
          );
        });
      }
    }
  }

  testWidgets('tap targets, contrast and labels in both themes', (
    tester,
  ) async {
    final handle = tester.ensureSemantics();
    try {
      _narrowPhone(tester);
      for (final brightness in Brightness.values) {
        await tester.pumpWidget(
          _harness(_button(onPressed: () {}), brightness: brightness),
        );
        await tester.pumpAndSettle();
        await expectLater(tester, meetsGuideline(androidTapTargetGuideline));
        await expectLater(tester, meetsGuideline(iOSTapTargetGuideline));
        await expectLater(tester, meetsGuideline(textContrastGuideline));
        await expectLater(tester, meetsGuideline(labeledTapTargetGuideline));
      }
    } finally {
      handle.dispose();
    }
  });

  for (final direction in TextDirection.values) {
    testWidgets('long localized label at 320dp, 2x, ${direction.name}', (
      tester,
    ) async {
      _narrowPhone(tester);
      const label = 'Lieferadresse für Alexandra Konstantinidis speichern';
      await tester.pumpWidget(
        _harness(
          BrandButton(
            label: label,
            busyLabel: 'Adresse wird gespeichert',
            busy: true,
            onPressed: () {},
          ),
          textScale: 2,
          direction: direction,
        ),
      );
      await tester.pump(const Duration(milliseconds: 200));
      expect(tester.takeException(), isNull);
      final textRect = tester.getRect(find.text(label));
      final buttonRect = tester.getRect(find.byType(BrandButton));
      expect(buttonRect.contains(textRect.topLeft), isTrue);
      expect(buttonRect.contains(textRect.bottomRight), isTrue);
    });
  }

  testWidgets('single localized semantics label and usable tap action', (
    tester,
  ) async {
    final handle = tester.ensureSemantics();
    try {
      var taps = 0;
      for (final state in ['idle', 'busy', 'disabled']) {
        await tester.pumpWidget(
          _harness(
            BrandButton(
              label: 'Speichern',
              busyLabel: 'Wird gespeichert',
              busy: state == 'busy',
              onPressed: state == 'disabled' ? null : () => taps++,
            ),
          ),
        );
        final node = tester.getSemantics(find.text('Speichern'));
        expect(node.label, 'Speichern');
        expect(node.value, state == 'busy' ? 'Wird gespeichert' : '');
        expect(node.flagsCollection.isButton, isTrue);
        expect(
          node.flagsCollection.isEnabled,
          state == 'idle' ? Tristate.isTrue : Tristate.isFalse,
        );
        expect(
          node.getSemanticsData().hasAction(SemanticsAction.tap),
          state == 'idle',
        );
        if (state == 'idle') {
          tester.binding.performSemanticsAction(
            SemanticsActionEvent(
              type: SemanticsAction.tap,
              nodeId: node.id,
              viewId: tester.view.viewId,
            ),
          );
          expect(taps, 1);
        }
      }
    } finally {
      handle.dispose();
    }
  });

  testWidgets('busy keeps geometry and active contrast in both themes', (
    tester,
  ) async {
    for (final brightness in Brightness.values) {
      await tester.pumpWidget(
        _harness(_button(onPressed: () {}), brightness: brightness),
      );
      await tester.pumpAndSettle();
      final idle = tester.getSize(find.byType(BrandButton));
      await tester.pumpWidget(
        _harness(_button(busy: true, onPressed: () {}), brightness: brightness),
      );
      await tester.pump(const Duration(milliseconds: 200));
      expect(tester.getSize(find.byType(BrandButton)), idle);
      final style = tester
          .widget<FilledButton>(find.byType(FilledButton))
          .style!;
      final scheme = buildTheme(brightness).colorScheme;
      expect(
        style.backgroundColor!.resolve({WidgetState.disabled}),
        scheme.primary,
      );
      expect(
        style.foregroundColor!.resolve({WidgetState.disabled}),
        scheme.onPrimary,
      );
    }
  });

  testWidgets('reduced motion stops progress animation', (tester) async {
    final button = _button(busy: true, onPressed: () {});
    await tester.pumpWidget(_harness(button));
    expect(find.byType(CircularProgressIndicator), findsOneWidget);
    await tester.pumpWidget(_harness(button, reducedMotion: true));
    await tester.pumpAndSettle();
    expect(find.byType(CircularProgressIndicator), findsNothing);
    expect(find.byIcon(Icons.hourglass_empty), findsOneWidget);
    final style = tester.widget<FilledButton>(find.byType(FilledButton)).style!;
    expect(style.animationDuration, Duration.zero);
    expect(style.splashFactory, NoSplash.splashFactory);
    expect(tester.hasRunningAnimations, isFalse);
  });

  testWidgets(
    'pointer, Enter and Space activate; busy/disabled block repeats',
    (tester) async {
      var taps = 0;
      await tester.pumpWidget(_harness(_button(onPressed: () => taps++)));
      await tester.tap(find.text(_label));
      await tester.sendKeyEvent(LogicalKeyboardKey.tab);
      await tester.pumpAndSettle();
      final style = tester
          .widget<FilledButton>(find.byType(FilledButton))
          .style!;
      expect(
        style.side!.resolve({WidgetState.focused})!.color,
        buildTheme(Brightness.light).colorScheme.onSurface,
      );
      await tester.sendKeyEvent(LogicalKeyboardKey.enter);
      await tester.sendKeyEvent(LogicalKeyboardKey.space);
      expect(taps, 3);
      for (final busy in [true, false]) {
        await tester.pumpWidget(
          _harness(_button(busy: busy, onPressed: busy ? () => taps++ : null)),
        );
        await tester.tap(find.text(_label));
        await tester.sendKeyEvent(LogicalKeyboardKey.enter);
        await tester.sendKeyEvent(LogicalKeyboardKey.space);
        expect(taps, 3);
      }
    },
  );

  for (final (name, priorField, moves, restored) in [
    ('returns when nothing else took it', false, false, true),
    ('stays in the field it fell back to', true, false, false),
    ('stays where the user moved it', false, true, false),
  ]) {
    testWidgets('after busy, keyboard focus $name', (tester) async {
      final field = FocusNode();
      final cancel = FocusNode();
      addTearDown(field.dispose);
      addTearDown(cancel.dispose);
      Widget form(bool busy) => _harness(
        Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            if (priorField) TextField(focusNode: field),
            _button(busy: busy, onPressed: () {}),
            TextButton(
              focusNode: cancel,
              onPressed: () {},
              child: const Text('Cancel'),
            ),
          ],
        ),
      );
      bool focused() => Focus.of(tester.element(find.text(_label))).hasFocus;

      await tester.pumpWidget(form(false));
      if (priorField) {
        field.requestFocus();
        await tester.pump();
      }
      await tester.sendKeyEvent(LogicalKeyboardKey.tab);
      await tester.pump();
      expect(focused(), isTrue);

      await tester.pumpWidget(form(true));
      await tester.pump(const Duration(milliseconds: 200));
      expect(focused(), isFalse);
      if (moves) {
        cancel.requestFocus();
        await tester.pump();
      }

      await tester.pumpWidget(form(false));
      await tester.pumpAndSettle();
      expect(focused(), restored);
      expect(field.hasFocus, priorField);
      expect(cancel.hasFocus, moves);
    });
  }

  test('tokens copy and interpolate spacing, shape and motion', () {
    const start = AppTokens.light;
    final end = start.copyWith(
      spacingSm: 12,
      spacingMd: 20,
      spacingLg: 32,
      radiusControl: 20,
      pressDuration: const Duration(milliseconds: 200),
    );
    final half = start.lerp(end, 0.5);
    expect(half.spacingSm, 10);
    expect(half.spacingMd, 18);
    expect(half.spacingLg, 28);
    expect(half.radiusControl, 15);
    expect(half.pressDuration, const Duration(milliseconds: 160));
    expect(start.copyWith().spacingMd, start.spacingMd);
    expect(start.lerp(end, 1).radiusControl, end.radiusControl);
    expect(start.lerp(null, 0.5), same(start));
  });
}
```
