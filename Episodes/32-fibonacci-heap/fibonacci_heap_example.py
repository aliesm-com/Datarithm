class Node:
    def __init__(self, key):
        self.key = key
        self.parent = None
        self.children = []
        self.marked = False


class FibonacciHeap:
    def __init__(self):
        self.roots = []
        self.min = None

    def insert(self, key):                 # O(1): just a new root
        node = Node(key)
        self.roots.append(node)
        if self.min is None or key < self.min.key:
            self.min = node
        return node

    def extract_min(self):                 # O(log n) amortized
        z = self.min
        if z is None:
            raise IndexError("extract_min from empty heap")
        for child in z.children:           # children become roots
            child.parent = None
            self.roots.append(child)
        self.roots.remove(z)
        self.consolidate()
        return z.key

    def consolidate(self):                 # link trees of equal degree
        by_degree = {}
        for node in self.roots:
            while len(node.children) in by_degree:
                other = by_degree.pop(len(node.children))
                if other.key < node.key:
                    node, other = other, node
                other.parent = node
                other.marked = False
                node.children.append(other)
            by_degree[len(node.children)] = node
        self.roots = list(by_degree.values())
        self.min = min(self.roots, key=lambda n: n.key, default=None)

    def decrease_key(self, node, new_key):  # O(1) amortized
        if new_key > node.key:
            raise ValueError("new key is greater than current key")
        node.key = new_key
        parent = node.parent
        if parent and node.key < parent.key:
            self.cut(node)
            while parent.parent:           # cascading cut
                if not parent.marked:
                    parent.marked = True
                    break
                grand = parent.parent
                self.cut(parent)
                parent = grand
        if node.key < self.min.key:
            self.min = node

    def cut(self, node):
        node.parent.children.remove(node)
        node.parent = None
        node.marked = False
        self.roots.append(node)


if __name__ == "__main__":
    heap = FibonacciHeap()
    nodes = {k: heap.insert(k) for k in [7, 18, 38, 24, 17, 23, 21, 39, 41]}
    print("roots after inserts:", [n.key for n in heap.roots])

    print("extract_min ->", heap.extract_min())
    print("roots after consolidate:", [n.key for n in heap.roots])

    heap.decrease_key(nodes[41], 2)
    print("decrease 41 -> 2, min is", heap.min.key)

    print("all keys in order:", [heap.extract_min() for _ in range(8)])

    # Edge case: extract from an empty heap
    try:
        heap.extract_min()
    except IndexError as error:
        print("error:", error)
