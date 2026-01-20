# CEP-3: File System Directory Structure Simulation

A Python-based in-memory file system simulation that demonstrates the implementation of core data structures (Trees, Hash Tables, and Stacks) from scratch.

## 📋 Project Overview

This project simulates an operating system's file system supporting:

- Create/delete files and directories
- Search files by name
- Traverse directory paths
- Display hierarchical structure

**All data structures are implemented from scratch without using Python's built-in `dict`, `list`, or `set`.**

## 🗂️ Project Structure

```
file/
├── main.py              # Entry point with CLI menu
├── README.md            # This file
└── src/
    ├── __init__.py
    ├── file_node.py     # Tree node representing files/directories
    ├── filesystem.py    # Main file system operations
    ├── hash_table.py    # Custom hash table implementation
    ├── stack.py         # Custom stack implementation
    └── tree.py          # Tree traversal utilities
```

## 🚀 How to Run

### Prerequisites

- Python 3.6 or higher

### Step-by-Step Instructions

1. **Open Terminal/Command Prompt**
2. **Navigate to the project directory**

   ```bash
   cd path/to/file
   ```

3. **Run the program**

   ```bash
   python main.py
   ```

4. **You will see the system overview and menu**

## 📖 Menu Options

| Option | Description                               |
| ------ | ----------------------------------------- |
| 1      | Create a new directory                    |
| 2      | Create a new file                         |
| 3      | Delete a file or directory                |
| 4      | Search for a file by name                 |
| 5      | Change directory (navigate into a folder) |
| 6      | Go back to previous directory             |
| 7      | Show current path                         |
| 8      | List contents of current directory        |
| 9      | Display the full tree structure           |
| 10     | Show data structure mapping               |
| 11     | Show complexity analysis                  |
| 12     | Show sample execution output              |
| 0      | Exit the program                          |

## 💡 Usage Examples

### Creating a Directory

```
Select option: 1
Directory path (absolute or relative): /projects
```

**Output:** `Directory 'projects' created under '/'`

### Creating a File

```
Select option: 2
File path (absolute or relative): /projects/readme.txt
```

**Output:** `File 'readme.txt' created under '/projects'`

### Displaying Tree Structure

```
Select option: 9
```

**Output:**

```
/
  projects/
    readme.txt
```

### Navigating Directories

```
Select option: 5
Target directory: /projects
```

**Output:** `Changed directory to '/projects'`

### Searching for a File

```
Select option: 4
Name to search: readme.txt
Directory to search in (leave blank for current):
```

**Output:** `Found 'readme.txt' at /projects/readme.txt`

### Going Back

```
Select option: 6
```

**Output:** `Returned to '/'`

## 🔧 Data Structures Used

| Structure      | Implementation                                | Purpose                            |
| -------------- | --------------------------------------------- | ---------------------------------- |
| **Tree**       | `FileNode` with parent/child/sibling pointers | Directory hierarchy                |
| **Hash Table** | Custom with chaining                          | O(1) file/directory lookup         |
| **Stack**      | Linked list based                             | Navigation history & DFS traversal |

## ⏱️ Complexity Analysis

| Operation      | Time Complexity      |
| -------------- | -------------------- |
| Create/Delete  | O(depth) + O(1) hash |
| Search         | O(1) expected        |
| Tree Traversal | O(n)                 |
| Navigation     | O(1)                 |
| Space          | O(n) linear          |

## 📝 Path Formats

- **Absolute path**: Starts with `/` (e.g., `/projects/data`)
- **Relative path**: Relative to current directory (e.g., `data`, `../backup`)
- **Special paths**: `.` (current), `..` (parent)

## ⚠️ Constraints

- No duplicate names within the same directory
- Special characters not allowed: `< > : " | ? * \`
- Empty paths are not allowed
- Cannot delete the root directory

## 👨‍💻 Author

CEP-3 Data Structures Project

---

_This simulation runs entirely in-memory and does not interact with the actual OS file system._
</CodeContent>
<parameter name="EmptyFile">false
