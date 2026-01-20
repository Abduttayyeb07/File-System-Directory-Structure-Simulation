"""Encapsulates CEP-3 compliant file system operations using Tree, HashTable, and Stack."""

from .file_node import FileNode
from .stack import Stack
from .tree import FileTree


class FileSystem:
    """In-memory CEP-3 file system: Tree for directory modeling, HashTable for fast lookup, Stack for navigation."""

    def __init__(self):
        self.root = FileNode("/", True)
        self.current = self.root
        self.navigation_stack = Stack()
        self.file_tree = FileTree(self.root)

    @staticmethod
    def _generate_segments(path):
        segment = ""
        for character in path:
            if character == "/":
                if segment:
                    yield segment
                    segment = ""
                continue
            segment += character
        if segment:
            yield segment

    @staticmethod
    def _split_parent_child(path):
        trimmed = path.strip()
        if trimmed == "":
            return "", ""
        if trimmed == "/":
            return "/", ""
        if trimmed.endswith("/") and trimmed != "/":
            trimmed = trimmed.rstrip("/")
        last_slash = trimmed.rfind("/")
        if last_slash == -1:
            return "", trimmed
        parent = trimmed[:last_slash]
        if parent == "":
            parent = "/"
        child = trimmed[last_slash + 1 :]
        return parent, child

    @staticmethod
    def _is_descendant(node, ancestor):
        cursor = node
        while cursor is not None:
            if cursor == ancestor:
                return True
            cursor = cursor.parent
        return False

    def resolve_path(self, path):
        if path is None or path == "" or path == ".":
            return self.current
        trimmed = path.strip()
        if trimmed == "/":
            return self.root
        node = self.root if trimmed.startswith("/") else self.current
        for segment in self._generate_segments(trimmed):
            if segment == ".":
                continue
            if segment == "..":
                node = node.parent if node.parent is not None else node
                continue
            if not node.is_directory:
                return None
            child = node.find_child(segment)
            if child is None:
                return None
            node = child
        return node

    def create_entry(self, path, is_directory):
        if path is None or path.strip() == "":
            return False, "Path cannot be empty"
        parent_path, name = self._split_parent_child(path)
        if not name or name in {".", ".."}:
            return False, "Invalid entry name"
        if "/" in name:
            return False, "Name cannot contain '/'"
        # Check for special characters
        invalid_chars = '<>:"|?*\\'
        for char in invalid_chars:
            if char in name:
                return False, f"Name cannot contain special character '{char}'"
        parent = self.resolve_path(parent_path)
        if parent is None or not parent.is_directory:
            return False, "Invalid parent directory"
        if parent.has_child(name):
            return False, "Name already exists"
        new_node = FileNode(name, is_directory)
        if not parent.add_child(new_node):
            return False, "Failed to register new entry"
        entry_type = "Directory" if is_directory else "File"
        return True, f"{entry_type} '{name}' created under '{self._node_path(parent)}'"

    def delete_entry(self, path):
        target = self.resolve_path(path)
        if target is None or target == self.root:
            return False, "Cannot delete specified target"
        parent = target.parent
        if parent is None:
            return False, "Target has no parent"
        should_reset = self._is_descendant(self.current, target)
        removed = parent.remove_child(target.name)
        if removed is None:
            return False, "Removal failed"
        self._delete_subtree(removed)
        if should_reset:
            self.current = self.root
        return True, f"Deleted subtree rooted at '{target.name}'"

    def _delete_subtree(self, node):
        stack = Stack()
        stack.push(node)
        while not stack.is_empty():
            current = stack.pop()
            child = current.first_child
            while child is not None:
                stack.push(child)
                child = child.next_sibling
            current.first_child = None
            current.entries = None
            current.next_sibling = None
            current.parent = None

    def change_directory(self, path):
        target = self.resolve_path(path)
        if target is None or not target.is_directory:
            return False, "Target not found or not a directory"
        self.navigation_stack.push(self.current)
        self.current = target
        return True, f"Changed directory to '{self._node_path(self.current)}'"

    def go_back(self):
        previous = self.navigation_stack.pop()
        if previous is None:
            return False, "Navigation stack is empty"
        self.current = previous
        return True, f"Returned to '{self._node_path(self.current)}'"

    def list_current_directory_string(self):
        listing = ""
        child = self.current.first_child
        while child is not None:
            suffix = "/" if child.is_directory else ""
            listing += f"  - {child.name}{suffix}\n"
            child = child.next_sibling
        return listing.rstrip("\n") if listing else "  (empty directory)"

    def search(self, name, path=None):
        directory = self.resolve_path(path) if path is not None else self.current
        if directory is None or not directory.is_directory:
            return False, "Search target must be a directory"
        target = directory.find_child(name)
        if target is None:
            return False, "Name not found"
        return True, target

    def display_tree(self, writer=print):
        def printer(node, depth):
            indent = "  " * depth
            # Fix: Don't add suffix to root node (which is already "/")
            if node.name == "/":
                suffix = ""
            else:
                suffix = "/" if node.is_directory else ""
            writer(f"{indent}{node.name}{suffix}")
        self.file_tree.depth_first_display(printer)

    def _node_path(self, node):
        if node is None:
            return "/"
        path_stack = Stack()
        cursor = node
        while cursor is not None and cursor != self.root:
            path_stack.push(cursor.name)
            cursor = cursor.parent
        if path_stack.is_empty():
            return "/"
        result = ""
        while not path_stack.is_empty():
            result += "/" + path_stack.pop()
        return result

    def current_path(self):
        return self._node_path(self.current)

    @staticmethod
    def structure_mapping():
        return (
            "Tree -> FileNode parent/child pointers model directories and files."\
            "\nHash Table -> Each directory keeps a HashTable for quick name lookups and duplication checks."\
            "\nStack -> Navigation and DFS cleanup use a Stack for constant-time state updates."
        )

    @staticmethod
    def complexity_summary():
        return (
            "Create/Delete: O(depth) tree traversal plus amortized O(1) hash bucket updates."\
            "\nSearch: O(1) expected per directory because directories are backed by HashTables."\
            "\nTraversal: Stack-driven DFS visits each node once, so complexity is O(n)."\
            "\nNavigation: Stack pushes/pops stay O(1); path building is proportional to depth."\
            "\nSpace: Each FileNode holds fixed pointers and hash entries, so space grows linearly."
        )
