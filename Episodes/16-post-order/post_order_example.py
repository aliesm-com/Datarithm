class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def post_order(node, result):
    if node is None:
        return result
    post_order(node.left, result)   # left
    post_order(node.right, result)  # right
    result.append(node.value)       # node
    return result


if __name__ == "__main__":
    #        1
    #       / \
    #      2   3
    #     / \   \
    #    4   5   6
    root = Node(1, Node(2, Node(4), Node(5)), Node(3, None, Node(6)))
    print("post-order:", post_order(root, []))

    # Edge cases
    print("empty tree ->", post_order(None, []))
    print("single node ->", post_order(Node(7), []))
