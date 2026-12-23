# Platform Channels, FFI & Android 15 Production Release Hygiene

## 1. Typed Platform Channels & Thread-Safety

Hand-rolled stringly-typed `MethodChannel` maps silently drift between Dart, Kotlin, and Swift. Prefer **`pigeon`** for compile-time generated platform interfaces, or wrap `MethodChannel` behind a strict Dart repository interface.

### 3 Critical Native Bridge Failure Modes
1. **Calling `MethodChannel.invokeMethod` from a native background thread**: Android throws `Methods marked with @UiThread must be executed on the main thread`. Wrap native callbacks in `Handler(Looper.getMainLooper()).post { result.success(...) }` or Kotlin `withContext(Dispatchers.Main)`.
2. **Release AOT tree-shaking native-invoked Dart callbacks**: Annotate any Dart callback invoked via FFI or background isolates (`firebase_messaging`, WorkManager) with `@pragma('vm:entry-point')` or release builds silently fail.
3. **Unbounded `EventChannel` streams**: Always cancel native sensor/BLE listeners inside `StreamHandler.onCancel` to avoid battery drain and memory leaks after widget disposal.

## 2. Android 14/15 Compliance & Security Hardening

- **16 KB Page-Size Alignment (Android 15+)**: Verify all bundled `.so` native libraries (NDK / FFI / third-party SDKs) are aligned to 16 KB ELF page boundaries for Google Play compliance on newer ARM64 devices.
- **Edge-to-Edge Insets**: Handle system bars explicitly via `SafeArea` and `SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge)` instead of assuming opaque status bars.
- **Zero Plaintext Secrets**: Store refresh tokens and biometric keys in `flutter_secure_storage` (Android Keystore / iOS Keychain), never `SharedPreferences`.
- **R8 & Split Debug Symbols**:
  ```bash
  flutter build appbundle --release --obfuscate --split-debug-info=build/symbols
  ```
  Archive `build/symbols/` per release tag so Crashlytics/Sentry stack traces remain symbolicated.

## 3. Automated Testing & ADB Verification Matrix

| Layer | Tooling | Command |
| :--- | :--- | :--- |
| Static & lint | `dart analyze` / `flutter analyze` | `flutter analyze --fatal-infos` |
| Unit + Widget + Golden | `flutter_test` | `flutter test --coverage` |
| Device E2E | `integration_test` / Patrol | `flutter test integration_test/app_test.dart -d <adb-serial>` |
| Live Device Triage | ADB logcat & frame stats | `adb logcat -s flutter:V AndroidRuntime:E` / `adb shell dumpsys gfxinfo <pkg> framestats` |
