"""Tree utilities for traversing file system directories with DFS semantics."""

from .stack import Stack


class FileTree:
    def __init__(self, root_node):
        self.root = root_node

    def depth_first_display(self, printer):
        stack = Stack()
        stack.push((self.root, 0))
        while not stack.is_empty():
            current_node, depth = stack.pop()
            printer(current_node, depth)
            child = current_node.first_child
            temporary = Stack()
            while child is not None:
                temporary.push(child)
                child = child.next_sibling
            while not temporary.is_empty():
                stack.push((temporary.pop(), depth + 1))
