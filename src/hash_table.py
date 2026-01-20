"""Custom hash table storing directory entries without built-in containers."""

class HashBucket:
    def __init__(self, key, value, next_bucket=None):
        self.key = key
        self.value = value
        self.next_bucket = next_bucket


class SlotNode:
    def __init__(self, index):
        self.index = index
        self.bucket_head = None
        self.next_slot = None


class HashTable:
    def __init__(self, capacity=17):
        self.capacity = capacity
        self.size = 0
        self.slots = None
        self._build_slots()

    def _build_slots(self):
        previous = None
        for index in range(self.capacity):
            slot = SlotNode(index)
            if previous is None:
                self.slots = slot
            else:
                previous.next_slot = slot
            previous = slot

    def _hash_key(self, key):
        total = 0
        for character in key:
            total = (total * 31 + ord(character)) % self.capacity
        return total

    def _locate_slot(self, index):
        current = self.slots
        while current is not None:
            if current.index == index:
                return current
            current = current.next_slot
        return None

    def _find_bucket(self, slot, key):
        current = slot.bucket_head
        while current is not None:
            if current.key == key:
                return current
            current = current.next_bucket
        return None

    def insert(self, key, value):
        bucket_index = self._hash_key(key)
        slot = self._locate_slot(bucket_index)
        if slot is None:
            return False
        existing = self._find_bucket(slot, key)
        if existing is not None:
            return False
        new_bucket = HashBucket(key, value, slot.bucket_head)
        slot.bucket_head = new_bucket
        self.size += 1
        return True

    def get(self, key):
        slot = self._locate_slot(self._hash_key(key))
        if slot is None:
            return None
        bucket = self._find_bucket(slot, key)
        return bucket.value if bucket is not None else None

    def remove(self, key):
        slot = self._locate_slot(self._hash_key(key))
        if slot is None or slot.bucket_head is None:
            return False
        current = slot.bucket_head
        previous = None
        while current is not None:
            if current.key == key:
                if previous is None:
                    slot.bucket_head = current.next_bucket
                else:
                    previous.next_bucket = current.next_bucket
                self.size -= 1
                return True
            previous = current
            current = current.next_bucket
        return False

    def contains(self, key):
        return self.get(key) is not None

    def iterate(self):
        slot = self.slots
        while slot is not None:
            bucket = slot.bucket_head
            while bucket is not None:
                yield bucket.key, bucket.value
                bucket = bucket.next_bucket
            slot = slot.next_slot
