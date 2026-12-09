class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0


if __name__ == "__main__":
    plates = Stack()
    for plate in [1, 2, 3]:
        plates.push(plate)
        print("push", plate, "->", plates.items)

    print("pop  ->", plates.pop(), "| stack:", plates.items)
    print("peek ->", plates.peek())
    print("pop  ->", plates.pop(), "| stack:", plates.items)
    print("pop  ->", plates.pop(), "| stack:", plates.items)

    # Edge case: popping an empty stack
    try:
        plates.pop()
    except IndexError as error:
        print("error:", error)
