"""Command-line interface for the CEP-3 file system simulation."""

from src.filesystem import FileSystem


def build_sample_execution():
    sample_fs = FileSystem()
    entries = []
    sample_fs.create_entry("/docs", True)
    entries.append("1) Created directory '/docs'")
    sample_fs.create_entry("/docs/plan.md", False)
    entries.append("2) Created file '/docs/plan.md'")
    sample_fs.create_entry("/docs/projects", True)
    entries.append("3) Created directory '/docs/projects'")
    sample_fs.create_entry("/docs/projects/design.txt", False)
    entries.append("4) Created file '/docs/projects/design.txt'")
    tree_lines = []
    sample_fs.display_tree(tree_lines.append)
    entries.append("5) Directory tree snapshot:")
    entries.extend(f"   {line}" for line in tree_lines)
    found, result = sample_fs.search("design.txt", "/docs/projects")
    detail = f"found at {sample_fs._node_path(result)}" if found else "not found"
    entries.append(f"6) Search 'design.txt' in '/docs/projects' -> {detail}")
    return "\n".join(entries)


def print_system_description(fs, sample_output):
    print("\n== System overview & assumptions ==")
    print("- CEP-3 simulation runs entirely in-memory using FileNode trees without touching the OS filesystem.")
    print("- Every directory or file is built with custom Tree, Hash Table, and Stack members.")
    print("\n== Data structure implementations ==")
    print(fs.structure_mapping())
    print("\n== File system operations (code) ==")
    print("- The operations in filesystem.py (create_entry, delete_entry, search, display_tree, change_directory, go_back, list_current_directory_string) coordinate the required behaviors and structural guarantees.")
    print("\n== Complexity analysis ==")
    print(fs.complexity_summary())
    print("\n== Sample execution output ==")
    print(sample_output)


def print_menu():
    print("\nAvailable operations:")
    print(" 1) Create directory")
    print(" 2) Create file")
    print(" 3) Delete entry")
    print(" 4) Search entry")
    print(" 5) Change directory")
    print(" 6) Back")
    print(" 7) Show current path")
    print(" 8) List current directory")
    print(" 9) Display tree")
    print("10) Show data structure map")
    print("11) Show complexity summary")
    print("12) Show sample execution output")
    print(" 0) Exit")


def main():
    fs = FileSystem()
    sample_output = build_sample_execution()
    print_system_description(fs, sample_output)
    while True:
        print_menu()
        choice = input("Select option: ").strip()
        if choice == "1":
            path = input("Directory path (absolute or relative): ").strip()
            success, message = fs.create_entry(path, True)
            print(message)
        elif choice == "2":
            path = input("File path (absolute or relative): ").strip()
            success, message = fs.create_entry(path, False)
            print(message)
        elif choice == "3":
            path = input("Path to delete: ").strip()
            success, message = fs.delete_entry(path)
            print(message)
        elif choice == "4":
            name = input("Name to search: ").strip()
            path = input("Directory to search in (leave blank for current): ").strip()
            search_path = path if path else None
            success, result = fs.search(name, search_path)
            if success:
                print(f"Found '{name}' at {fs._node_path(result)}")
            else:
                print(result)
        elif choice == "5":
            path = input("Target directory: ").strip()
            success, message = fs.change_directory(path)
            print(message)
        elif choice == "6":
            success, message = fs.go_back()
            print(message)
        elif choice == "7":
            print(f"Current path: {fs.current_path()}")
        elif choice == "8":
            print(fs.list_current_directory_string())
        elif choice == "9":
            fs.display_tree()
        elif choice == "10":
            print(fs.structure_mapping())
        elif choice == "11":
            print(fs.complexity_summary())
        elif choice == "12":
            print(sample_output)
        elif choice == "0":
            print("Exiting CEP-3 file system simulation.")
            break
        else:
            print("Unknown option, please pick a number from the menu.")


if __name__ == "__main__":
    main()
