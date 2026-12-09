class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    return node.height if node else 0


def update(node):
    node.height = 1 + max(height(node.left), height(node.right))


def balance(node):
    return height(node.left) - height(node.right) if node else 0


def rotate_right(y):
    x = y.left
    y.left, x.right = x.right, y
    update(y)
    update(x)
    return x


def rotate_left(x):
    y = x.right
    x.right, y.left = y.left, x
    update(x)
    update(y)
    return y


def rebalance(node):
    update(node)
    if balance(node) > 1:                  # left heavy
        if balance(node.left) < 0:         # LR
            node.left = rotate_left(node.left)
        return rotate_right(node)          # LL
    if balance(node) < -1:                 # right heavy
        if balance(node.right) > 0:        # RL
            node.right = rotate_right(node.right)
        return rotate_left(node)           # RR
    return node


def insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    return rebalance(node)


def delete(node, key):
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        successor = node.right
        while successor.left:
            successor = successor.left
        node.key = successor.key
        node.right = delete(node.right, successor.key)
    return rebalance(node)


def pre_order(node):
    return [node.key] + pre_order(node.left) + pre_order(node.right) if node else []


if __name__ == "__main__":
    root = None
    for key in [10, 20, 30, 40, 50, 25]:
        root = insert(root, key)
        print(f"insert {key}: root={root.key} pre-order={pre_order(root)}")

    for key in [40, 50]:
        root = delete(root, key)
        print(f"delete {key}: root={root.key} pre-order={pre_order(root)}")

    # Edge case: sorted input stays short instead of becoming a chain
    chain = None
    for key in range(1, 8):
        chain = insert(chain, key)
    print("insert 1..7 -> height", height(chain))
