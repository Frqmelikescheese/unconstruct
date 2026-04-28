# unconstruct-gui

A GUI tool that scans your project directory recursively and generates a tree-view structure that can be saved to a file. The reverse of constract - instead of creating files from a structure, it creates a structure from your files.

## Features

- **Recursive Scanning**: Scans entire project directories recursively
- **Tree View Generation**: Creates a visual tree structure with ├── and └── characters
- **GUI Interface**: Dark-themed Tkinter GUI inspired by Monaco editor
- **Save to File**: Export the tree structure to a text file
- **Smart Filtering**: Automatically ignores hidden files and directories (starting with `.`)

## Installation

### Prerequisites

- Python 3.x
- Tkinter (usually comes with Python, install `tk` package on Arch Linux)

### Linux (Arch)

```bash
sudo pacman -S tk
```

### Linux (Debian/Ubuntu)

```bash
sudo apt-get install python3-tk
```

## Usage

1. Run the application:
   ```bash
   cd constract-gui
   python3 constract.py
   ```

2. Click "Browse" to select a folder to scan
3. Click "Generate Tree" to create the tree view
4. Optionally click "Save to File" to export the structure

## How it Works

The tool recursively walks through your project directory and generates a tree-like text representation:

```
my-project/
├── src/
│   ├── main.py
│   └── utils/
│       └── helpers.py
├── tests/
│   └── test_main.py
└── README.md
```

## License

Custom License for Frqme Tools
