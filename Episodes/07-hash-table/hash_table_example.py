class HashTable:
    def __init__(self, size=13):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def hash(self, key):
        return key % self.size

    def insert(self, key, value):
        bucket = self.buckets[self.hash(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def search(self, key):
        bucket = self.buckets[self.hash(key)]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        bucket = self.buckets[self.hash(key)]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[i]
                return True
        return False


if __name__ == "__main__":
    table = HashTable(13)
    for key, value in [(50, "Ali"), (24, "Sara"), (7, "Reza")]:
        table.insert(key, value)
        print(f"insert {key} -> bucket {table.hash(key)}")

    print("bucket 11:", table.buckets[11])
    print("search 24 ->", table.search(24))

    table.delete(50)
    print("delete 50 -> bucket 11:", table.buckets[11])

    # Edge cases
    print("search 99 ->", table.search(99))
    print("delete 99 ->", table.delete(99))
