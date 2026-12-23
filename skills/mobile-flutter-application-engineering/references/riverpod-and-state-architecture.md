# Riverpod 2.x/3.0 Reactive Architecture & Lifecycle Mastery

## 1. Provider Selection & Lifecycle Discipline

| State Type | Riverpod Primitive | Key Rule |
| :--- | :--- | :--- |
| Synchronous UI filter / derived state | `@riverpod` / `NotifierProvider` | Derive synchronously inside `build()` via `ref.watch`; never store duplicate derived copies |
| Remote async resource / paginated feed | `@riverpod` / `AsyncNotifierProvider` | Render via `AsyncValue.when(data:, loading:, error:)` and expose explicit mutation methods on the notifier |
| Ephemeral screen-scoped controller | `.autoDispose` (default in `@riverpod`) | Keep alive conditionally via `final link = ref.keepAlive();` + `Timer` for transient back-navigation caching |
| Immutable singletons (Dio, Drift DB) | `Provider` overridden in `ProviderScope` | Inject fakes cleanly in tests via `ProviderContainer(overrides: [...])` |

## 2. Eliminating `setState() after dispose` & Rebuild Storms

1. **Select Granular Subfields**: Inside `build()`, use `ref.watch(userProvider.select((u) => u.valueOrNull?.avatarUrl))` so unrelated field updates (like `lastSeenAt`) never trigger full subtree rebuilds.
2. **Guarded Async Side-Effects**: Check `if (!ref.mounted) return;` (Riverpod 3.0) or track disposal via `ref.onDispose()` before mutating state after an `await`.
3. **Riverpod 3.0 Capabilities**: Leverage automatic exponential-backoff retry for failed providers, offline persistence hooks backed by SQLite/Drift, and clean mutation state tracking without hand-rolled `isSubmitting` booleans.

## 3. Offline-First Sync & Deterministic Testing

```dart
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('user notifier surfaces error state cleanly on repository failure', () async {
    final container = ProviderContainer(
      overrides: [
        userRepoProvider.overrideWithValue(FailingFakeUserRepo()),
      ],
    );
    addTearDown(container.dispose);

    await expectLater(
      container.read(userListProvider.future),
      throwsA(isA<NetworkException>()),
    );
    expect(container.read(userListProvider).hasError, isTrue);
  });
}
```
- **Offline Queue Rule**: Write user mutations to local Drift/SQLite with a pending status immediately for optimistic UI, then flush via a connectivity-aware background queue with idempotency keys rather than firing unpersisted HTTP calls.
