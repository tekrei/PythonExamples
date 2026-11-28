#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Modern Tkinter (ttk.Treeview) tabanlı dizin ve özyinelemeli boyut görüntüleyici."""

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, ttk


def format_size(num_bytes: int) -> str:
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024:
            return f"{size:.1f} {unit}" if unit != "B" else f"{int(size)} B"
        size /= 1024
    return f"{size:.1f} PB"


class FileUtilities:
    """Dizin listeleme ve özyinelemeli boyut hesaplama araçları."""

    def list_directory(self, directory: Path) -> list[Path]:
        try:
            return sorted(
                directory.iterdir(),
                key=lambda p: (not p.is_dir(), p.name.lower()),
            )
        except PermissionError:
            return []

    def size(self, path: Path) -> int:
        if path.is_symlink():
            return 0
        try:
            if path.is_dir():
                return sum(self.size(child) for child in self.list_directory(path))
            return path.stat().st_size
        except OSError:
            return 0


class TreeViewerApp:
    """Klasör ve dosya boyutlarını tablo halinde gösteren Tkinter arayüzü."""

    def __init__(self, master: tk.Tk) -> None:
        self.master = master
        self.master.title("PythonExamples — TreeViewer")
        self.master.geometry("680x500")

        self.file_utilities = FileUtilities()
        self.current_dir = Path.cwd()
        self.item_paths: dict[str, Path] = {}

        self._setup_ui()
        self.load_directory(self.current_dir)

    def _setup_ui(self) -> None:
        top_bar = ttk.Frame(self.master, padding=8)
        top_bar.pack(fill=tk.X)

        ttk.Button(top_bar, text="⬆ Üst Dizin", command=self.go_up).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(top_bar, text="📂 Dizin Seç...", command=self.choose_directory).pack(side=tk.LEFT)
        ttk.Button(top_bar, text="Çıkış", command=self.master.quit).pack(side=tk.RIGHT)

        self.path_var = tk.StringVar()
        ttk.Label(self.master, textvariable=self.path_var, padding=(10, 2)).pack(fill=tk.X)

        tree_frame = ttk.Frame(self.master, padding=8)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        columns = ("type", "size")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="tree headings")
        self.tree.heading("#0", text="Ad", anchor=tk.W)
        self.tree.heading("type", text="Tür", anchor=tk.W)
        self.tree.heading("size", text="Boyut", anchor=tk.E)

        self.tree.column("#0", width=380, stretch=True)
        self.tree.column("type", width=110, stretch=False)
        self.tree.column("size", width=120, anchor=tk.E, stretch=False)

        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<Double-1>", self._on_double_click)

    def go_up(self) -> None:
        parent = self.current_dir.parent
        if parent != self.current_dir:
            self.load_directory(parent)

    def choose_directory(self) -> None:
        selected = filedialog.askdirectory(initialdir=self.current_dir)
        if selected:
            self.load_directory(Path(selected))

    def load_directory(self, directory: Path) -> None:
        self.current_dir = directory.resolve()
        self.path_var.set(f"Konum: {self.current_dir}")

        self.tree.delete(*self.tree.get_children())
        self.item_paths.clear()

        for entry in self.file_utilities.list_directory(self.current_dir):
            is_dir = entry.is_dir()
            label = f"📁 {entry.name}" if is_dir else f"📄 {entry.name}"
            kind = "Klasör" if is_dir else "Dosya"
            size_text = format_size(self.file_utilities.size(entry))

            row_id = self.tree.insert("", tk.END, text=label, values=(kind, size_text))
            self.item_paths[row_id] = entry

    def _on_double_click(self, _event: tk.Event) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        target = self.item_paths.get(selected[0])
        if target and target.is_dir():
            self.load_directory(target)


def main() -> None:
    root = tk.Tk()
    TreeViewerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
