from collections import deque


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.popleft()

    def is_empty(self):
        return len(self.items) == 0


if __name__ == "__main__":
    line = Queue()
    for person in [1, 2, 3]:
        line.enqueue(person)
        print("enqueue", person, "->", list(line.items))

    print("dequeue ->", line.dequeue(), "| queue:", list(line.items))
    line.enqueue(4)
    print("enqueue 4 ->", list(line.items))
    print("dequeue ->", line.dequeue(), "| queue:", list(line.items))

    # Edge case: dequeue from an empty queue
    empty = Queue()
    try:
        empty.dequeue()
    except IndexError as error:
        print("error:", error)
