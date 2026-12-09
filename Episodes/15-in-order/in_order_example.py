class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def in_order(node, result):
    if node is None:
        return result
    in_order(node.left, result)   # left
    result.append(node.value)     # node
    in_order(node.right, result)  # right
    return result


if __name__ == "__main__":
    # A binary search tree:
    #        8
    #       / \
    #      3   10
    #     / \    \
    #    1   6    14
    root = Node(8, Node(3, Node(1), Node(6)), Node(10, None, Node(14)))
    print("in-order:", in_order(root, []))  # sorted for a BST

    # Edge cases
    print("empty tree ->", in_order(None, []))
    print("single node ->", in_order(Node(7), []))
