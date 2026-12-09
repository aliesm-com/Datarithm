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
    for key in [10, 5, 7, 20, 30, 25, 28]:
        tree.insert(key)
        print(f"insert {key}: {tree.pre_order()}")
    print("black height:", tree.black_height())

    # Edge case: inserting into an empty tree makes a black root
    single = RedBlackTree()
    single.insert(1)
    print("single insert ->", single.pre_order())
