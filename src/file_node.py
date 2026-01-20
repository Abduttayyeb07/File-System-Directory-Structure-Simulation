"""Node representing files and directories without built-in containers."""

from .hash_table import HashTable


class FileNode:
    def __init__(self, name, is_directory=True):
        self.name = name
        self.is_directory = is_directory
        self.parent = None
        self.first_child = None
        self.next_sibling = None
        self.entries = HashTable() if is_directory else None

    def add_child(self, child_node):
        if self.entries is not None and not self.entries.insert(child_node.name, child_node):
            return False
        child_node.parent = self
        child_node.next_sibling = self.first_child
        self.first_child = child_node
        return True

    def remove_child(self, child_name):
        previous = None
        current = self.first_child
        while current is not None:
            if current.name == child_name:
                if previous is None:
                    self.first_child = current.next_sibling
                else:
                    previous.next_sibling = current.next_sibling
                if self.entries is not None:
                    self.entries.remove(child_name)
                current.parent = None
                current.next_sibling = None
                return current
            previous = current
            current = current.next_sibling
        return None

    def find_child(self, name):
        if self.entries is None:
            return None
        return self.entries.get(name)

    def has_child(self, name):
        return self.entries.contains(name) if self.entries is not None else False
