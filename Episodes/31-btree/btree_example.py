class BTreeNode:
    def __init__(self, leaf=True):
        self.keys = []
        self.children = []
        self.leaf = leaf


class BTree:
    def __init__(self, t):
        self.t = t                      # each non-root node has t-1 .. 2t-1 keys
        self.root = BTreeNode()

    def search(self, key, node=None):
        node = node or self.root
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        if i < len(node.keys) and node.keys[i] == key:
            return True
        return False if node.leaf else self.search(key, node.children[i])

    # ---------- insert ----------
    def insert(self, key):
        if len(self.root.keys) == 2 * self.t - 1:   # full root: grow upward
            new_root = BTreeNode(leaf=False)
            new_root.children.append(self.root)
            self.split_child(new_root, 0)
            self.root = new_root
        self.insert_non_full(self.root, key)

    def split_child(self, parent, i):
        t, full = self.t, parent.children[i]
        right = BTreeNode(leaf=full.leaf)
        parent.keys.insert(i, full.keys[t - 1])     # middle key moves up
        parent.children.insert(i + 1, right)
        right.keys, full.keys = full.keys[t:], full.keys[:t - 1]
        if not full.leaf:
            right.children, full.children = full.children[t:], full.children[:t]

    def insert_non_full(self, node, key):
        i = len(node.keys) - 1
        while i >= 0 and key < node.keys[i]:
            i -= 1
        i += 1
        if node.leaf:
            node.keys.insert(i, key)
            return
        if len(node.children[i].keys) == 2 * self.t - 1:
            self.split_child(node, i)
            if key > node.keys[i]:
                i += 1
        self.insert_non_full(node.children[i], key)

    # ---------- delete ----------
    def delete(self, key):
        if not self.search(key):
            return False                                    # missing key: leave the tree alone
        self._delete(self.root, key)
        if not self.root.keys and not self.root.leaf:
            self.root = self.root.children[0]               # tree shrinks
        return True

    def _delete(self, node, key):
        t = self.t
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        if i < len(node.keys) and node.keys[i] == key:
            if node.leaf:                                   # case 1
                node.keys.pop(i)
            elif len(node.children[i].keys) >= t:           # case 2a: predecessor
                pred = node.children[i]
                while not pred.leaf:
                    pred = pred.children[-1]
                node.keys[i] = pred.keys[-1]
                self._delete(node.children[i], node.keys[i])
            elif len(node.children[i + 1].keys) >= t:       # case 2b: successor
                succ = node.children[i + 1]
                while not succ.leaf:
                    succ = succ.children[0]
                node.keys[i] = succ.keys[0]
                self._delete(node.children[i + 1], node.keys[i])
            else:                                           # case 2c: merge
                self.merge(node, i)
                self._delete(node.children[i], key)
        elif not node.leaf:                                 # case 3
            if len(node.children[i].keys) == t - 1:
                if i > 0 and len(node.children[i - 1].keys) >= t:
                    child, left = node.children[i], node.children[i - 1]
                    child.keys.insert(0, node.keys[i - 1])
                    node.keys[i - 1] = left.keys.pop()
                    if not left.leaf:
                        child.children.insert(0, left.children.pop())
                elif i < len(node.keys) and len(node.children[i + 1].keys) >= t:
                    child, right = node.children[i], node.children[i + 1]
                    child.keys.append(node.keys[i])
                    node.keys[i] = right.keys.pop(0)
                    if not right.leaf:
                        child.children.append(right.children.pop(0))
                else:
                    if i == len(node.keys):
                        i -= 1
                    self.merge(node, i)
            self._delete(node.children[i], key)

    def merge(self, node, i):
        left, right = node.children[i], node.children.pop(i + 1)
        left.keys += [node.keys.pop(i)] + right.keys
        left.children += right.children

    def levels(self):
        result, level = [], [self.root]
        while level:
            result.append([n.keys for n in level])
            level = [c for n in level for c in n.children]
        return result


if __name__ == "__main__":
    tree = BTree(t=2)
    for key in [10, 20, 5, 6, 12, 30, 7, 17]:
        tree.insert(key)
    print("after inserts:", tree.levels())
    print("search 12 ->", tree.search(12), "| search 13 ->", tree.search(13))

    for key in [6, 10, 20]:
        tree.delete(key)
        print(f"delete {key}:", tree.levels())

    # Edge case: deleting a key that is not there changes nothing
    print("delete 99 ->", tree.delete(99), "| tree:", tree.levels())
