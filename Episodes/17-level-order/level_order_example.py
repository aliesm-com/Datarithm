from collections import deque


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


if __name__ == "__main__":
    #        1
    #       / \
    #      2   3
    #     / \   \
    #    4   5   6
    root = Node(1, Node(2, Node(4), Node(5)), Node(3, None, Node(6)))
    print("level-order:", level_order(root))

    # Edge cases
    print("empty tree ->", level_order(None))
    print("single node ->", level_order(Node(7)))
