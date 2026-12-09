class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def search(self, target):
        current = self.head
        while current is not None:
            if current.data == target:
                return current
            current = current.next
        return None

    def insert_front(self, data):
        node = Node(data)
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        self.head = node
        return node

    def delete(self, node):
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next is not None:
            node.next.prev = node.prev

    def delete_key(self, key):
        node = self.search(key)
        if node is None:
            return False
        self.delete(node)
        return True

    def __str__(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.data))
            current = current.next
        return " <-> ".join(values) if values else "(empty)"


if __name__ == "__main__":
    chain = DoublyLinkedList()
    for value in [4, 3, 2]:
        chain.insert_front(value)
    print("start:      ", chain)

    found = chain.search(3)
    print("search 3:   ", found.data if found else None)
    print("search 7:   ", chain.search(7))

    chain.insert_front(1)
    print("insert 1:   ", chain)

    two = chain.search(2)
    chain.delete(two)
    print("delete 2:   ", chain)
    print("3.prev:     ", chain.search(3).prev.data)

    # Edge cases
    chain.delete_key(1)
    print("delete head:", chain, "| head =", chain.head.data)
    chain.delete_key(4)
    print("delete tail:", chain)
    chain.delete_key(3)
    print("delete last:", chain, "| head =", chain.head)
    print("delete 9:   ", chain.delete_key(9))
