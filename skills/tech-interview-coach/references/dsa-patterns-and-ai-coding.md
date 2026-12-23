# DSA Pattern Matrix & AI-Era Coding Assessment Guide

## 1. Constraint-First Complexity Triangulation

Before choosing a data structure, read input bounds `N` to eliminate invalid time complexities in 10 seconds:

| Input Bound `N` | Target Time Complexity | Typical Algorithmic Families |
|---|---|---|
| `N <= 12` | `O(N!)` or `O(2^N)` | Permutations, backtracking, exact TSP bitmask |
| `N <= 22` | `O(2^N · N)` | Bitmask DP, subset meet-in-the-middle |
| `N <= 500` | `O(N^3)` | Floyd-Warshall, interval DP |
| `N <= 5,000` | `O(N^2)` | 2D DP, all-pairs comparison |
| `N <= 10^5` | `O(N log N)` or `O(N)` | Sorting, heap, binary search on answer, mono-stack/deque, union-find, prefix/sliding window |
| `N >= 10^7` | `O(log N)` or `O(1)` | Binary search, math/modular arithmetic, matrix exponentiation |

## 2. Core High-ROI Patterns (14 Patterns > 500 Memorized Problems)

1. **Sliding Window & Two Pointers**: Variable-window invariant (`expand right`, `shrink left while invalid`). Watch negative numbers—prefix sum + hashmap replaces sliding window when elements can be `< 0`.
2. **Monotonic Stack / Deque**: Next greater/smaller element, histogram area, sliding window max (`O(N)` amortized).
3. **Binary Search on Answer Space**: Monotonic feasibility predicate `ok(mid)` over capacity/speed/time (`min_max` or `max_min`).
4. **Top-K / Two-Heap Streaming**: Median maintenance, merge K sorted streams, task scheduler.
5. **Intervals & Sweep Line**: Sort by start (merge/insert) or end (non-overlapping greedy), or `+1/-1` event sweep.
6. **Graphs (BFS, Dijkstra, TopoSort, Union-Find)**: Shortest unweighted -> BFS; non-negative weights -> Dijkstra (`dist[u]` stale-entry skip!); cycle/ordering -> Kahn's BFS TopoSort.
7. **Trees (DFS post-order return-tuple vs top-down state)** & **Trie (prefix/bitwise XOR)**.
8. **Dynamic Programming**: Define `dp[state]` meaning in plain English first, verify base cases and transition order, then space-compress if 1D suffices.

## 3. AI-Era Coding Interviews (2026+ Dual Format)

Companies increasingly run two distinct coding signals—coach candidates explicitly on *both*:
- **AI-Augmented Pair/Take-Home Rounds**: Interviewers watch *how* you direct the assistant—whether you specify invariants/edge cases upfront, review generated diffs critically, spot subtle off-by-one/concurrency/N+1 bugs, and write adversarial tests rather than blindly pasting code.
- **Zero-AI Core Fundamentals Rounds**: Strict no-autocomplete environments testing concurrency (`asyncio`/mutexes/deadlocks), memory/tokenization parsers, rate limiters, or algorithmic rigor by hand. Never rely on library magic without knowing its complexity.
