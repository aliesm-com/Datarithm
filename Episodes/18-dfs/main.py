"""
Episode 18 — Depth-First Search (DFS)
جست‌وجوی عمق‌اول

Go as deep as possible along one path, then backtrack.
Like pre-order on a tree, but a graph can have cycles, so we keep
a `visited` set. With an adjacency list it runs in O(V + E).
Use cases shown: reachability, connected components, cycle detection.
"""

from __future__ import annotations

Graph = dict[str, list[str]]


def dfs_recursive(graph: Graph, node: str, visited: set[str], order: list[str]) -> list[str]:
    visited.add(node)
    order.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs_recursive(graph, neighbour, visited, order)
    return order


def dfs_iterative(graph: Graph, start: str) -> list[str]:
    """Explicit stack (episode 05) instead of recursion."""
    visited: set[str] = set()
    order: list[str] = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbour in reversed(graph[node]):  # keep the same order as recursion
            if neighbour not in visited:
                stack.append(neighbour)
    return order


def connected_components(graph: Graph) -> list[list[str]]:
    visited: set[str] = set()
    components = []
    for node in graph:
        if node not in visited:
            components.append(dfs_recursive(graph, node, visited, []))
    return components


def has_cycle_directed(graph: Graph) -> bool:
    """White/gray/black colouring: a gray neighbour means a back edge."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {node: WHITE for node in graph}

    def visit(node: str) -> bool:
        color[node] = GRAY
        for neighbour in graph[node]:
            if color[neighbour] == GRAY:
                return True
            if color[neighbour] == WHITE and visit(neighbour):
                return True
        color[node] = BLACK
        return False

    return any(color[n] == WHITE and visit(n) for n in graph)


def main() -> None:
    #   A --- B --- D        G --- H
    #   |     |
    #   C --- E --- F
    graph: Graph = {
        "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E"],
        "D": ["B"], "E": ["B", "C", "F"], "F": ["E"],
        "G": ["H"], "H": ["G"],
    }
    print(f"DFS from A (recursive): {dfs_recursive(graph, 'A', set(), [])}")
    print(f"DFS from A (iterative): {dfs_iterative(graph, 'A')}")
    print(f"connected components:   {connected_components(graph)}\n")

    tasks: Graph = {"wake": ["coffee"], "coffee": ["code"], "code": []}
    loop: Graph = {"a": ["b"], "b": ["c"], "c": ["a"]}
    print(f"cycle in wake->coffee->code? {has_cycle_directed(tasks)}")
    print(f"cycle in a->b->c->a?         {has_cycle_directed(loop)}\n")

    print("Edge case: single isolated node")
    print(f"  {dfs_iterative({'X': []}, 'X')}")


if __name__ == "__main__":
    main()
