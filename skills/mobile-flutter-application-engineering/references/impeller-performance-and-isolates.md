# Impeller (Vulkan/Metal) Rendering Optimization & Dart Isolates

## 1. Living Inside the 8.3ms Frame Budget (120Hz)

Flutter 3.27+ enables **Impeller on Vulkan** by default for modern Android devices (and removed Skia completely from iOS in 3.29). Impeller eliminates runtime shader compilation jank by pre-compiling pipelines, shifting the performance bottleneck to **CPU UI build time**, **offscreen render-target passes (`saveLayer`)**, and **memory bandwidth**.

### Top 4 Impeller Frame-Drop Traps
1. **Unbounded `Opacity` / `ColorFiltered` / `BackdropFilter`**: Wrapping large subtrees triggers offscreen `saveLayer` GPU pass allocations every frame. Prefer `AnimatedOpacity` / `FadeTransition` (or directly tinting `TextStyle.color` / `BoxDecoration.color` with alpha) and clip `BackdropFilter` tightly.
2. **Missing `RepaintBoundary` Around Continuous Animations**: Without a `RepaintBoundary`, a spinning `CircularProgressIndicator` or ticker invalidates and repaints its entire static parent scaffold.
3. **Large `ListView` Without Lazy Builders or `itemExtent`**: Eager `Column(children: items.map(...))` lays out every item upfront; use `ListView.builder` / `SliverList.builder` and provide `itemExtent` or `prototypeItem` for O(1) scroll-offset jumps.
4. **Uncached High-Res Images**: Decoding 4000px camera photos at full resolution starves GPU texture memory; pass `cacheWidth` / `cacheHeight` to `Image.network` / `Image.file` matching logical pixels $\times$ `devicePixelRatio`.

## 2. Dart 3 Isolates for Non-Blocking Work

Any synchronous work exceeding ~2ms (JSON decoding >50KB, image resizing, PBKDF2 hashing, Drift batch transforms) belongs off the root UI isolate:

```dart
import 'dart:convert';
import 'dart:isolate';

Future<List<CatalogItem>> parseCatalogOffMainThread(String rawJson) {
  return Isolate.run(() {
    final decoded = jsonDecode(rawJson) as List<dynamic>;
    return decoded
        .map((e) => CatalogItem.fromJson(e as Map<String, dynamic>))
        .toList(growable: false);
  });
}
```
- **Isolate Payload Rule**: Never pass `BuildContext`, `MethodChannel`, or unsendable native handles into `Isolate.run()`; pass raw `String`, `Uint8List`, or `TransferableTypedData` (`BackgroundIsolateBinaryMessenger` only if platform-channel calls from background isolates are strictly needed).

## 3. Profiling Gate on Real Hardware

Never benchmark animations in `--debug` mode (JIT + unoptimized assertions distort timings by 5x–10x). Always profile on a physical mid-range Android phone:
```bash
flutter run --profile -d <device-id>
```
Inspect Flutter DevTools Timeline for UI thread >8ms or Raster thread >8ms spikes and toggle "Highlight Repaints" / "Track Widget Rebuilds".
