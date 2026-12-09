<div align="center">

<img src="assets/datarithm-banner.svg" alt="Datarithm — Data Structures & Algorithms" width="720" />

# Datarithm

**32 episodes · Data Structures & Algorithms · From Big-O to Fibonacci Heaps**

A prerequisite-aware learning path covering algorithm analysis, core data structures,
sorting, trees, graphs, and advanced structures — with code landing in this repo
week by week.

<br/>

[![Episodes](https://img.shields.io/badge/Episodes-32-1a1a2e?style=for-the-badge&labelColor=0f0f1a)](#episode-catalog)
[![Schedule](https://img.shields.io/badge/Schedule-Sun%20%26%20Wed%20·%2018%3A00%20Tehran-e94560?style=for-the-badge&labelColor=0f0f1a)](#schedule)
[![License](https://img.shields.io/badge/License-GPLv3-16213e?style=for-the-badge&labelColor=0f0f1a)](LICENSE)
[![Language](https://img.shields.io/badge/Code-Python-0f3460?style=for-the-badge&labelColor=0f0f1a)](Episodes)
[![YouTube](https://img.shields.io/badge/YouTube-@Aliespire-ff0000?style=for-the-badge&logo=youtube&labelColor=0f0f1a)](https://www.youtube.com/@Aliespire)

</div>

---

## About

**Datarithm** is ordered so each episode only depends on earlier ones.
We start with a shared language for analyzing algorithms, lay down the core data-structure
building blocks, move from simple to advanced sorting, walk trees and graphs side by side,
and finish with AVL, Red-Black trees, B-Trees, and Fibonacci heaps.

Each episode lives in its own folder under [`Episodes/`](Episodes).
The videos are published on YouTube at [@Aliespire](https://www.youtube.com/@Aliespire); every released episode links to its video in the catalog below.

---

## Schedule

| | |
| :--- | :--- |
| **Release days** | Sunday & Wednesday |
| **Time** | 18:00 Tehran |
| **Episodes** | 32 |
| **Span** | 15 Nov 2026 → 3 Mar 2027 |

> 18:00 is a couple of hours before peak evening watch time, so YouTube has room to push the video.

---

## Repository layout

```text
Datarithm/
├── Episodes/
│   ├── 01-analyzing-algorithms-intro/
│   ├── 02-asymptotic-notation/
│   ├── …
│   └── 32-fibonacci-heap/
├── LICENSE
└── README.md
```

Every episode is a standalone directory for that week's code, examples, and notes.

---

## Episode catalog

### Phase 1 — Shared language: algorithm analysis

> Before any data structure, we need a way to measure speed — otherwise comparisons mean nothing.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 01 | Analyzing Algorithms: Intro | [`01-analyzing-algorithms-intro`](Episodes/01-analyzing-algorithms-intro) | 15 Nov 2026 | [▶ Watch](https://www.youtube.com/watch?v=hc5CPyXrRV8) |
| 02 | Asymptotic Notation | [`02-asymptotic-notation`](Episodes/02-asymptotic-notation) | 18 Nov 2026 | [▶ Watch](https://www.youtube.com/watch?v=8X12nGoXu9A) |
| 03 | Big-O Notation | [`03-big-o-notation`](Episodes/03-big-o-notation) | 22 Nov 2026 | [▶ Watch](https://www.youtube.com/watch?v=tLHlOaM1diE) |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 01 | ✅ Published | — | |
| 02 | ✅ Published | 1 | |
| 03 | ✅ Published | 2 | |

</details>

---

### Phase 2 — Core data structures & search

> Linked lists, stacks, queues, and hash tables are the building blocks of the rest of the series. Queues show up in BFS; stacks show up in DFS.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 04 | Linked List | [`04-linked-list`](Episodes/04-linked-list) | 25 Nov 2026 | — |
| 05 | Stack | [`05-stack`](Episodes/05-stack) | 29 Nov 2026 | — |
| 06 | Queue | [`06-queue`](Episodes/06-queue) | 2 Dec 2026 | — |
| 07 | Hash Table | [`07-hash-table`](Episodes/07-hash-table) | 6 Dec 2026 | — |
| 08 | Binary Search | [`08-binary-search`](Episodes/08-binary-search) | 9 Dec 2026 | — |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 04 | — | 3 | |
| 05 | — | 4 | |
| 06 | — | 4 | |
| 07 | — | 3 | |
| 08 | — | 3 | |

</details>

---

### Phase 3 — Sorting

> Simple to complex, compared side by side. Heap sort is intentionally delayed until after heaps.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 09 | Bubble Sort | [`09-bubble-sort`](Episodes/09-bubble-sort) | 13 Dec 2026 | — |
| 10 | Selection Sort | [`10-selection-sort`](Episodes/10-selection-sort) | 16 Dec 2026 | — |
| 11 | Insertion Sort | [`11-insertion-sort`](Episodes/11-insertion-sort) | 20 Dec 2026 | — |
| 12 | Merge Sort | [`12-merge-sort`](Episodes/12-merge-sort) | 23 Dec 2026 | — |
| 13 | Quick Sort | [`13-quick-sort`](Episodes/13-quick-sort) | 27 Dec 2026 | — |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 09 | — | 3 | |
| 10 | — | 9 | |
| 11 | — | 10 | |
| 12 | — | 3, 11 | |
| 13 | — | 12 | |

</details>

---

### Phase 4 — Tree & graph traversal

> Depth-first tree walks lead straight into DFS; level-order leads into BFS — a tree is a special kind of graph.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 14 | Pre-order | [`14-pre-order`](Episodes/14-pre-order) | 30 Dec 2026 | — |
| 15 | In-order | [`15-in-order`](Episodes/15-in-order) | 3 Jan 2027 | — |
| 16 | Post-order | [`16-post-order`](Episodes/16-post-order) | 6 Jan 2027 | — |
| 17 | Level-order | [`17-level-order`](Episodes/17-level-order) | 10 Jan 2027 | — |
| 18 | Depth-First Search (DFS) | [`18-dfs`](Episodes/18-dfs) | 13 Jan 2027 | — |
| 19 | Breadth-First Search (BFS) | [`19-bfs`](Episodes/19-bfs) | 17 Jan 2027 | — |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 14 | — | 5 | |
| 15 | — | 14 | |
| 16 | — | 14 | |
| 17 | — | 6, 14 | |
| 18 | — | 5, 14 | |
| 19 | — | 6, 17 | |

</details>

---

### Phase 5 — Heaps & priority queues

> Heaps unlock heap sort and power Prim and Dijkstra.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 20 | Heap: Intro & Operations | [`20-heap`](Episodes/20-heap) | 20 Jan 2027 | — |
| 21 | Heap Sort | [`21-heap-sort`](Episodes/21-heap-sort) | 24 Jan 2027 | — |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 20 | — | 3, 17 | Heap intro / heap ops & priority queues |
| 21 | — | 13, 20 | |

</details>

---

### Phase 6 — Graph algorithms

> Minimum spanning trees first, then shortest paths, then max flow — among the most interview-heavy topics.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 22 | Prim | [`22-prim`](Episodes/22-prim) | 27 Jan 2027 | — |
| 23 | Kruskal | [`23-kruskal`](Episodes/23-kruskal) | 31 Jan 2027 | — |
| 24 | Dijkstra | [`24-dijkstra`](Episodes/24-dijkstra) | 3 Feb 2027 | — |
| 25 | Bellman–Ford | [`25-bellman-ford`](Episodes/25-bellman-ford) | 7 Feb 2027 | — |
| 26 | Floyd–Warshall | [`26-floyd-warshall`](Episodes/26-floyd-warshall) | 10 Feb 2027 | — |
| 27 | Ford–Fulkerson | [`27-ford-fulkerson`](Episodes/27-ford-fulkerson) | 14 Feb 2027 | — |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 22 | — | 18, 20 | |
| 23 | — | 22 | |
| 24 | — | 19, 20 | |
| 25 | — | 24 | Idea & theory / step-by-step example |
| 26 | — | 25 | |
| 27 | — | 19 | |

</details>

---

### Phase 7 — Balanced trees: AVL & Red-Black

> The densest stretch of the series. Once tree walks and rotations feel natural, AVL and Red-Black click much faster.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 28 | AVL Tree — Intro, Insert & Delete | [`28-avl-tree`](Episodes/28-avl-tree) | 17 Feb 2027 | — |
| 29 | Red-Black Tree I — Intro & Insert | [`29-red-black-tree-1`](Episodes/29-red-black-tree-1) | 21 Feb 2027 | — |
| 30 | Red-Black Tree II — Delete & Fixup | [`30-red-black-tree-2`](Episodes/30-red-black-tree-2) | 24 Feb 2027 | — |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 28 | — | 15, 16 | Intro & search / insert / delete |
| 29 | — | 28 | Rules / rotations / insert strategy |
| 30 | — | 29 | Delete / fixup after delete |

</details>

---

### Phase 8 — B-Tree

> Generalizing search trees to multi-key nodes — a bridge into databases.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 31 | B-Tree — Intro, Search, Insert & Delete | [`31-btree`](Episodes/31-btree) | 28 Feb 2027 | — |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 31 | — | 28 | Intro / properties / search / insert / delete |

</details>

---

### Phase 9 — Fibonacci heap

> The most advanced topic and a natural finale — it ties every earlier phase together.

| # | Topic | Folder | Date | Video |
| -: | :--- | :--- | :--- | :---: |
| 32 | Fibonacci Heap | [`32-fibonacci-heap`](Episodes/32-fibonacci-heap) | 3 Mar 2027 | — |

<details>
<summary>Episode details</summary>

| # | Status | Prerequisites | Notes |
| -: | :--- | :---: | :--- |
| 32 | — | 20, 24 | Amortized cost / insert & meld / extract-min / decrease-key / delete |

</details>

---

## Learning path

```text
  Algorithm analysis ──► Core data structures ──► Sorting
         │                                            │
         │                                            ▼
         │                                   Tree / graph traversal
         │                                            │
         │                      ┌─────────────────────┴─────────────────────┐
         │                      ▼                                           ▼
         │               Heaps & priority                              DFS / BFS
         │                      │                                           │
         │                      └──────────► Graph algorithms ◄─────────────┘
         │                                            │
         │                                            ▼
         │                               Balanced trees · B-Tree
         │                                            │
         └────────────────────────────────────────────┴──► Fibonacci heap
```

---

## Quick start

```bash
# clone
git clone https://github.com/<you>/Datarithm.git
cd Datarithm

# run episode 01
python Episodes/01-analyzing-algorithms-intro/main.py
```

---

## License

Released under the [GNU GPLv3](LICENSE).

<div align="center">

<br/>

```
            ·  D A T A R I T H M  ·
         think in structures · code in time
```

</div>
