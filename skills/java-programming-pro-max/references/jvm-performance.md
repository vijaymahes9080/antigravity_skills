# JVM Internals, Performance, GC, Profiling & Low-RAM Reference

Covers JVM architecture, bytecode, JIT compilation, garbage collectors,
JFR/JMC/JMH profiling, heap/stack analysis, latency vs throughput tuning,
and resource-constrained / container deployment.

## 1. JVM Internals: Classloading, Bytecode & JIT

- **Execution pipeline**: `.java` -> `javac` -> `.class` bytecode -> ClassLoader (`Bootstrap` -> `Platform` -> `App`) -> Interpreter (tier 0) -> C1 Client Compiler (tiers 1–3, profiling) -> C2 Server Compiler (tier 4, aggressive inlining/escape analysis/loop optimizations).
- **Inspect bytecode**: `javap -c -p -v MyClass.class` (verify `invokedynamic` lambdas, switch jump tables, bridge methods, monitor locks).
- **JIT optimizations**:
  - **Inlining**: controlled by bytecode size; keep hot methods small and monomorphic/bimorphic (megamorphic call sites defeat inlining).
  - **Escape analysis / scalar replacement**: non-escaping objects may be allocated on stack or eliminated altogether.
  - **On-Stack Replacement (OSR)**: compiles hot loops even before the enclosing method exits.
- **Warmup awareness**: never benchmark cold code. Account for classloading and C2 compilation warmup (or use OpenJDK AOT Cache `JEP 514–516` in JDK 25/26).

---

## 2. Garbage Collector Selection Guide

| Collector | Flag | Target Workload | Trade-off |
| :--- | :--- | :--- | :--- |
| **G1 GC** | `-XX:+UseG1GC` *(default everywhere in JDK 27 `JEP 523`)* | Balanced latency & throughput for general services | Good pause goals (~10–200ms); predictable |
| **Generational ZGC** | `-XX:+UseZGC` *(generational default in JDK 23+)* | Ultra-low latency (sub-ms p99/p99.9 pauses), medium-to-huge heaps | Slightly lower raw throughput & higher CPU/RAM overhead |
| **Generational Shenandoah** | `-XX:+UseShenandoahGC -XX:ShenandoahGCMode=generational` *(JDK 25 `JEP 521`)* | Low-pause concurrent GC (good alternative on OpenJDK builds) | Verify distribution includes Shenandoah |
| **Parallel GC** | `-XX:+UseParallelGC` | Batch/offline jobs maximizing pure throughput | Long Stop-The-World pauses |
| **Serial GC** | `-XX:+UseSerialGC` | Tiny single-core heaps (<256–512 MB) when lowest RSS matters | STW pauses; note JDK 27 switched default to G1 (`JEP 523`) |

### Compact Object Headers

- Experimental/product flag in **JDK 25** (`-XX:+UseCompactObjectHeaders`, `JEP 519`).
- **Enabled by default in JDK 27** (`JEP 534`), reducing per-object header overhead on 64-bit JVMs and improving heap density & CPU cache locality.

---

## 3. Profiling Workflow: JFR, JMC & JMH (Never Guess)

### Rule: Measure -> Hypothesize -> Change One Variable -> Re-Measure

1. **Java Flight Recorder (JFR)** — low-overhead (~1%) continuous production profiling:
   ```bash
   # Record 60s of profile data
   java -XX:StartFlightRecording=name=prod,duration=60s,filename=app.jfr,settings=profile -jar app.jar

   # Attach to a running JVM by PID
   jcmd <PID> JFR.start name=live settings=profile duration=60s filename=/tmp/live.jfr
   jcmd <PID> JFR.dump name=live filename=/tmp/live.jfr

   # Quick CLI summary without GUI
   jfr summary /tmp/live.jfr
   jfr print --events jdk.VirtualThreadPinned /tmp/live.jfr
   jfr print --events jdk.GarbageCollection /tmp/live.jfr
   ```
   - **JDK 25+ additions**: `JEP 509` CPU-Time Profiling (experimental), `JEP 518` Cooperative Sampling, `JEP 520` Method Timing & Tracing.
   - **JDK 27 addition**: `JEP 536` JFR In-Process Data Redaction (mask sensitive fields before leaving the process).
2. **JDK Mission Control (JMC)** — open `.jfr` files to inspect CPU flamegraphs, allocation hot spots, lock contention, IO latency, and GC pause timelines.
3. **JMH (Java Microbenchmark Harness)** — for microbenchmarks **only** (never `System.nanoTime()` in a `main()` loop!):
   - Configure `@Warmup`, `@Measurement`, `@Fork`, and consume results via `Blackhole` / return value to defeat dead-code elimination.
   - Use `-prof gc` to measure allocation rate (bytes/op) alongside latency/throughput.

---

## 4. Heap, Stack, Off-Heap & GC Diagnostics

```bash
# Thread dump (deadlocks, blocked threads, carrier exhaustion)
jcmd <PID> Thread.print > threads.txt
# JDK 21+ JSON dump including virtual threads
jcmd <PID> Thread.dump_to_file -format=json vthreads.json

# Heap histogram (fast, low pause)
jcmd <PID> GC.class_histogram | head -n 40

# Full heap dump (causes STW pause — careful in prod!)
jcmd <PID> GC.heap_dump /tmp/heap.hprof

# Native Memory Tracking (off-heap / direct buffers / metaspace / threads)
java -XX:NativeMemoryTracking=summary -jar app.jar
jcmd <PID> VM.native_memory summary
```

### Common Memory Failure Modes

- **Container OOMKill (`Exit 137`)**: `-Xmx` set too high relative to cgroup limit, ignoring Metaspace, thread stacks, code cache, and Netty/NIO direct buffers (`-XX:MaxDirectMemorySize`).
- **Metaspace leak**: dynamic classloader generation (e.g., bytecode proxies/scripts created per request).
- **Heap retention leak**: unbounded static `Map`/cache, unremoved listeners, `ThreadLocal` values in pooled threads (migrate to `ScopedValue` on JDK 25+), or unclosed streams/buffers.
- **High allocation rate**: excessive boxing, `String` concatenation in loops, huge intermediate stream collections, or verbose JSON logging on hot paths.

---

## 5. CPU, Latency & Throughput Optimization Checklist

- **Throughput**: reduce GC overhead, avoid lock contention (prefer `LongAdder` over `AtomicLong` under heavy contention, `ConcurrentHashMap` over synchronized `HashMap`), batch DB/network round trips.
- **Tail Latency (p99/p99.9)**: eliminate unbounded queues, cap timeouts, switch to Generational ZGC if GC pauses dominate, remove stop-the-world logging/sync IO on request threads, pre-size collections (`new ArrayList<>(expected)`).
- **Allocation Reduction**: inspect JFR *Object Allocation* flamegraph before micro-optimizing; reusing huge mutable buffers blindly can hurt GC generation assumptions more than short-lived TLAB allocations.

---

## 6. Resource-Constrained & Low-RAM Container Deployment

- **Always use percentage-based heap sizing in containers** (never hardcode `-Xmx` without headroom):
  ```bash
  java \
    -XX:MaxRAMPercentage=65.0 \
    -XX:InitialRAMPercentage=65.0 \
    -XX:+ExitOnOutOfMemoryError \
    -XX:+HeapDumpOnOutOfMemoryError \
    -XX:HeapDumpPath=/tmp/oom.hprof \
    -Xlog:gc*:stdout:time,level,tags \
    -jar app.jar
  ```
  - Use **60–75%** for standard JVMs (lower to 50–60% on small 256–512 MB containers or Netty/direct-buffer-heavy apps).
- **Shrink runtime image**: build custom stripped JRE with `jlink` (`--strip-debug --no-man-pages --no-header-files --compress=zip-6`) when not using a pre-built distroless image.
- **Startup optimization**: consider Class Data Sharing (`AppCDS`) / OpenJDK AOT Cache (`JEP 514–516`) before jumping straight to GraalVM Native Image.
- **CPU throttling**: be careful with strict Kubernetes CPU limits (CFS throttling causes artificial p99 spikes even at low average CPU).
