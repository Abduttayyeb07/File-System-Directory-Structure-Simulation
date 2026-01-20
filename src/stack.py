"""Stack implementation using singly linked nodes for navigation history."""

class StackNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next_node = next_node


class Stack:
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, element):
        self.top = StackNode(element, self.top)
        self._size += 1

    def pop(self):
        if self.top is None:
            return None
        result = self.top.value
        self.top = self.top.next_node
        self._size -= 1
        return result

    def peek(self):
        return self.top.value if self.top is not None else None

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size
