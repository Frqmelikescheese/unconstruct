import os
import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog

class StructureGenApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Project to Tree View (StructureGen)")
        self.root.geometry("900x700")
        self.root.configure(bg="#1e1e1e")

        self.label = tk.Label(root, text="Select a folder to generate its tree view:", fg="white", bg="#1e1e1e", font=("Segoe UI", 12))
        self.label.pack(pady=10)

        self.path_var = tk.StringVar()
        self.path_frame = tk.Frame(root, bg="#1e1e1e")
        self.path_frame.pack(fill="x", padx=20)
        self.path_entry = tk.Entry(self.path_frame, textvariable=self.path_var, bg="#252526", fg="#d4d4d4", font=("Consolas", 11), borderwidth=0)
        self.path_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.browse_btn = tk.Button(self.path_frame, text="Browse", command=self.browse_folder, bg="#007acc", fg="white", font=("Segoe UI", 10), padx=15, pady=2, relief=tk.FLAT)
        self.browse_btn.pack(side="right")

        self.text_area = scrolledtext.ScrolledText(root, wrap=tk.NONE, bg="#1e1e1e", fg="#d4d4d4",
                                                   insertbackground="white", font=("Consolas", 11),
                                                   undo=True, borderwidth=0, padx=10, pady=10)
        self.text_area.pack(expand=True, fill="both", padx=20, pady=10)

        self.button_frame = tk.Frame(root, bg="#1e1e1e")
        self.button_frame.pack(fill="x", pady=20)

        self.generate_btn = tk.Button(self.button_frame, text="Generate Tree", command=self.generate_tree,
                                       bg="#007acc", fg="white", font=("Segoe UI", 11, "bold"),
                                       padx=30, pady=5, relief=tk.FLAT)
        self.generate_btn.pack(side="right", padx=20)

        self.save_btn = tk.Button(self.button_frame, text="Save to File", command=self.save_tree,
                                   bg="#4CAF50", fg="white", font=("Segoe UI", 11, "bold"),
                                   padx=30, pady=5, relief=tk.FLAT)
        self.save_btn.pack(side="right", padx=10)

        self.info_label = tk.Label(self.button_frame, text="Tree will be displayed above.",
                                    fg="#888888", bg="#1e1e1e", font=("Segoe UI", 9))
        self.info_label.pack(side="left", padx=20)

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.path_var.set(folder)

    def generate_tree(self):
        path = self.path_var.get()
        if not path or not os.path.exists(path):
            messagebox.showwarning("Invalid Path", "Please select a valid folder.")
            return
        tree = self.scan_directory(path)
        self.text_area.delete("1.0", tk.END)
        self.text_area.insert("1.0", tree)

    def scan_directory(self, root_path):
        lines = []
        root_name = os.path.basename(root_path)
        lines.append(root_name + "/")
        self._scan_recursive(root_path, "", lines)
        return "\n".join(lines)

    def _scan_recursive(self, current_path, prefix, lines):
        try:
            items = sorted(os.listdir(current_path))
        except PermissionError:
            return
        dirs = [i for i in items if os.path.isdir(os.path.join(current_path, i)) and not i.startswith('.')]
        files = [i for i in items if os.path.isfile(os.path.join(current_path, i)) and not i.startswith('.')]
        all_items = dirs + files
        for idx, item in enumerate(all_items):
            full_path = os.path.join(current_path, item)
            is_last = idx == len(all_items) - 1
            connector = "└── " if is_last else "├── "
            lines.append(prefix + connector + item + ("/" if os.path.isdir(full_path) else ""))
            if os.path.isdir(full_path):
                extension = "    " if is_last else "│   "
                self._scan_recursive(full_path, prefix + extension, lines)

    def save_tree(self):
        content = self.text_area.get("1.0", tk.END)
        if not content.strip():
            messagebox.showwarning("Empty", "No tree to save.")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            with open(file_path, 'w') as f:
                f.write(content)
            messagebox.showinfo("Saved", f"Tree saved to:\n{file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = StructureGenApp(root)
    root.mainloop()
