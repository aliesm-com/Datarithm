RED, BLACK = "R", "B"


class Node:
    def __init__(self, key, color, nil=None):
        self.key = key
        self.color = color
        self.left = self.right = self.parent = nil


class RedBlackTree:
    def __init__(self):
        self.nil = Node(None, BLACK)
        self.root = self.nil

    def rotate_left(self, x):
        y = x.right
        x.right = y.left
        if y.left is not self.nil:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is self.nil:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def rotate_right(self, x):
        y = x.left
        x.left = y.right
        if y.right is not self.nil:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is self.nil:
            self.root = y
        elif x is x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def insert(self, key):
        z = Node(key, RED, self.nil)
        parent, node = self.nil, self.root
        while node is not self.nil:
            parent = node
            node = node.left if key < node.key else node.right
        z.parent = parent
        if parent is self.nil:
            self.root = z
        elif key < parent.key:
            parent.left = z
        else:
            parent.right = z
        self.insert_fixup(z)

    def insert_fixup(self, z):
        while z.parent.color == RED:
            grand = z.parent.parent
            if z.parent is grand.left:
                uncle = grand.right
                if uncle.color == RED:                # case 1: recolour
                    z.parent.color = uncle.color = BLACK
                    grand.color = RED
                    z = grand
                else:
                    if z is z.parent.right:           # case 2: triangle
                        z = z.parent
                        self.rotate_left(z)
                    z.parent.color = BLACK            # case 3: line
                    grand.color = RED
                    self.rotate_right(grand)
            else:
                uncle = grand.left
                if uncle.color == RED:
                    z.parent.color = uncle.color = BLACK
                    grand.color = RED
                    z = grand
                else:
                    if z is z.parent.left:
                        z = z.parent
                        self.rotate_right(z)
                    z.parent.color = BLACK
                    grand.color = RED
                    self.rotate_left(grand)
        self.root.color = BLACK

    def search(self, key):
        node = self.root
        while node is not self.nil and node.key != key:
            node = node.left if key < node.key else node.right
        return node

    def transplant(self, u, v):
        if u.parent is self.nil:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def delete(self, key):
        z = self.search(key)
        if z is self.nil:
            return False
        y, y_color = z, z.color
        if z.left is self.nil:
            x = z.right
            self.transplant(z, z.right)
        elif z.right is self.nil:
            x = z.left
            self.transplant(z, z.left)
        else:
            y = z.right
            while y.left is not self.nil:      # in-order successor
                y = y.left
            y_color = y.color
            x = y.right
            if y.parent is z:
                x.parent = y
            else:
                self.transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self.transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        if y_color == BLACK:
            self.delete_fixup(x)
        return True

    def delete_fixup(self, x):
        while x is not self.root and x.color == BLACK:
            if x is x.parent.left:
                w = x.parent.right
                if w.color == RED:                                   # case 1
                    w.color, x.parent.color = BLACK, RED
                    self.rotate_left(x.parent)
                    w = x.parent.right
                if w.left.color == BLACK and w.right.color == BLACK:  # case 2
                    w.color = RED
                    x = x.parent
                else:
                    if w.right.color == BLACK:                       # case 3
                        w.left.color, w.color = BLACK, RED
                        self.rotate_right(w)
                        w = x.parent.right
                    w.color = x.parent.color                         # case 4
                    x.parent.color = w.right.color = BLACK
                    self.rotate_left(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                if w.color == RED:
                    w.color, x.parent.color = BLACK, RED
                    self.rotate_right(x.parent)
                    w = x.parent.left
                if w.left.color == BLACK and w.right.color == BLACK:
                    w.color = RED
                    x = x.parent
                else:
                    if w.left.color == BLACK:
                        w.right.color, w.color = BLACK, RED
                        self.rotate_left(w)
                        w = x.parent.left
                    w.color = x.parent.color
                    x.parent.color = w.left.color = BLACK
                    self.rotate_right(x.parent)
                    x = self.root
        x.color = BLACK

    def pre_order(self, node=None, result=None):
        if result is None:
            node, result = self.root, []
        if node is not self.nil:
            result.append(f"{node.key}{node.color}")
            self.pre_order(node.left, result)
            self.pre_order(node.right, result)
        return result

    def black_height(self, node=None):
        node = self.root if node is None else node
        if node is self.nil:
            return 1
        left, right = self.black_height(node.left), self.black_height(node.right)
        if left != right or (node.color == RED and RED in (node.left.color, node.right.color)):
            raise AssertionError(f"rule broken at {node.key}")
        return left + (node.color == BLACK)


if __name__ == "__main__":
    tree = RedBlackTree()
    for key in [28, 12, 19, 18, 7, 17, 14, 16]:
        tree.insert(key)
    print("start:", tree.pre_order())

    for key in [17, 18, 19, 28]:
        tree.delete(key)
        print(f"delete {key}: {tree.pre_order()} | black height {tree.black_height()}")

    # Edge cases
    print("delete missing 99 ->", tree.delete(99))
    single = RedBlackTree()
    single.insert(1)
    single.delete(1)
    print("delete the only node -> empty?", single.root is single.nil)
