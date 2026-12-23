---
name: mobile-flutter-application-engineering
description: Flutter 3.27+ and Dart 3 mobile engineering covering Impeller (Vulkan/Metal) frame-budget optimization, Riverpod 2.x/3.0 reactive architecture, Dart Isolates, typed platform channels, and Android 15 ADB verification.
---

# Flutter 3.x, Impeller & Cross-Platform Mobile Engineering

A Flutter app can ace every widget test on an M-series MacBook and still drop 40% of its frames on a mid-range Android phone because an innocent `Opacity` wrapper forced Impeller to allocate offscreen `saveLayer` buffers every tick, or a 2MB JSON response ran on the root UI isolate and stalled touch input for 180 milliseconds.

## 1. Boundary Scope & Activation
- **Activate For**: Flutter 3.x / Dart 3.x applications (`pubspec.yaml`), Riverpod 2.x/3.0 state graphs, Impeller rendering optimization, `Isolate.run()` offloading, Kotlin/Swift platform channels (`pigeon`), Android Gradle/Manifest configuration, and ADB/Patrol testing.
- **Skip / Hand Off**: Pure web HTML/React apps (`react-nextjs-pro`) or native-only Swift/Kotlin projects without Flutter.

## 2. Veteran Mental Model: 8.3ms Frame Budget + Isolate/Channel Isolation

Target 120Hz phones rigorously: **you own 8.33ms total for Dart UI build + layout + Impeller rasterization**. Keep `build()` methods pure and local via `const` widgets and Riverpod `.select()`, push heavy parsing/crypto off the root isolate (`Isolate.run`), and isolate native device SDKs behind typed `pigeon`/repository interfaces so Dart code stays 100% testable in headless CI.

## 3. Production War Stories & Failure Modes
1. **Offscreen `saveLayer` Raster Bottlenecks Under Impeller**: Wrapping animated subtrees in `Opacity` or unclipped `BackdropFilter` allocates expensive GPU render passes every frame; use `AnimatedOpacity` / `FadeTransition` or alpha-tinted styles and wrap continuous animations in `RepaintBoundary`.
2. **Android Background-Thread `MethodChannel` Crash**: Returning a native Kotlin callback directly from an OkHttp/BLE worker thread crashes Android (`@UiThread` violation). Always marshal results back onto `Looper.getMainLooper()` (`Dispatchers.Main`).
3. **Silent AOT Tree-Shaking of Native Callbacks**: Background handlers (`firebase_messaging`, FFI callbacks) work in `--debug` JIT mode and vanish silently in `--release` AOT builds unless annotated with `@pragma('vm:entry-point')`.
4. **Riverpod Rebuild Storms & Post-Dispose Mutations**: Watching an entire `AsyncNotifier` instead of `.select(...)` rebuilds whole pages on unrelated field changes, and mutating state after `await` without checking `ref.mounted` throws lifecycle errors.

## 4. 2026–2040 Flutter & Android Invariants
- **Impeller Era (3.27–3.29+)**: Impeller runs by default on Vulkan-capable Android and exclusively on iOS (Skia removed). Profile frame times strictly in `--profile` mode on real hardware—never extrapolate from `--debug` JIT performance.
- **Riverpod 2.x/3.0 & Offline-First**: Use `@riverpod` codegen or `AsyncNotifierProvider`, `AsyncValue.when` for deterministic loading/empty/error UI, Drift/SQLite local caching with idempotent sync queues, and `ProviderContainer` overrides in tests.
- **Android 14/15 Store Compliance**: Enforce 16 KB ELF native `.so` page alignment, `edgeToEdge` window insets, `flutter_secure_storage` (Keystore/Keychain) instead of plaintext `SharedPreferences`, and R8 obfuscation with archived `--split-debug-info` symbols.

```dart
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

final usersProvider = AsyncNotifierProvider<UsersNotifier, List<String>>(UsersNotifier.new);

class UsersScreen extends ConsumerWidget {
  const UsersScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(usersProvider);
    return state.when(
      loading: () => const Center(child: CircularProgressIndicator()),
      error: (err, _) => Center(child: Text('Load failed: $err')),
      data: (users) => users.isEmpty
          ? const Center(child: Text('No records yet'))
          : ListView.builder(
              itemExtent: 56,
              itemCount: users.length,
              itemBuilder: (_, i) => ListTile(title: Text(users[i])),
            ),
    );
  }
}
```

## 5. Deep Reference Guides
- Riverpod 2.x/3.0 lifecycles, `.select()` rebuild control, offline persistence, and `ProviderContainer` tests: [references/riverpod-and-state-architecture.md](references/riverpod-and-state-architecture.md)
- Impeller Vulkan/Metal frame-budget checklists, `saveLayer` traps, and `Isolate.run()` offloading: [references/impeller-performance-and-isolates.md](references/impeller-performance-and-isolates.md)
- Typed platform channels (`pigeon`), `@pragma('vm:entry-point')`, Android 15 16KB alignment, R8, and ADB workflows: [references/platform-channels-and-android-release.md](references/platform-channels-and-android-release.md)

## 6. Verification Gates & Commands
```bash
flutter analyze --fatal-infos
flutter test --coverage
flutter build appbundle --release --obfuscate --split-debug-info=build/symbols
```
- **Pass Criteria**: Zero `flutter analyze` warnings/infos, 100% passing unit/widget/golden tests, real-device `flutter run --profile` timeline free of >8.3ms UI/Raster jank spikes, and clean `adb logcat` error checks.

## 7. Antigravity Workflow Integration
- **Pre-Code `/grill-me`**: Confirm target platforms (Android/iOS/Desktop/Web), state architecture (Riverpod vs existing Bloc), offline-sync expectations, and native hardware/permission needs before generating scaffolding.
- **Post-Incident `/learn`**: Capture Impeller Vulkan driver workarounds, Gradle JDK mismatches, or AOT `@pragma('vm:entry-point')` omissions in `learning_proposal.md`.
- **Deep `/boost`**: Escalate to `/boost` for stubborn DevTools raster-thread frame drops, FFI memory leaks, or offline CRDT/conflict-resolution sync designs.
- **Cross-Domain `/automatic-choose-skills`**: Coordinate accessibility semantics with `web-accessibility-wcag` (adapted to Flutter `Semantics`), API contracts with `fastapi-pro`/`software-api-documentation-openapi`, and release CI with `devops-ci-cd-github`.
