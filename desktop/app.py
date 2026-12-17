"""FUSION AI Knowledge Desktop Lite - minimal Tkinter interface."""
from __future__ import annotations

import os
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

from knowledge_store import KnowledgeStore


def data_directory() -> Path:
    base = os.environ.get("LOCALAPPDATA")
    root = Path(base) if base else Path.home() / ".local" / "share"
    return root / "FusionAIKnowledge"


class FusionKnowledgeApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("FUSION AI Knowledge • Desktop Lite")
        self.geometry("900x620")
        self.minsize(720, 500)
        self.store = KnowledgeStore(data_directory() / "knowledge.db")
        self._build()
        self.refresh()

    def _build(self):
        self.configure(bg="#0d1324")
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background="#0d1324")
        style.configure("TLabel", background="#0d1324", foreground="#e8edff")
        style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"), foreground="#8fb4ff")
        style.configure("TButton", padding=7)
        style.configure("Treeview", rowheight=28, background="#151f36", fieldbackground="#151f36", foreground="#e8edff")
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))

        root = ttk.Frame(self, padding=16)
        root.pack(fill="both", expand=True)
        ttk.Label(root, text="FUSION AI KNOWLEDGE", style="Header.TLabel").pack(anchor="w")
        ttk.Label(root, text="Desktop Lite  •  Local-first knowledge library").pack(anchor="w", pady=(2, 14))

        editor = ttk.LabelFrame(root, text="Add knowledge", padding=10)
        editor.pack(fill="x", pady=(0, 12))
        self.title_var = tk.StringVar()
        self.source_var = tk.StringVar()
        ttk.Label(editor, text="Title").grid(row=0, column=0, sticky="w")
        ttk.Entry(editor, textvariable=self.title_var).grid(row=0, column=1, sticky="ew", padx=8, pady=4)
        ttk.Label(editor, text="Source (optional)").grid(row=1, column=0, sticky="w")
        ttk.Entry(editor, textvariable=self.source_var).grid(row=1, column=1, sticky="ew", padx=8, pady=4)
        ttk.Label(editor, text="Content").grid(row=2, column=0, sticky="nw")
        self.content_box = tk.Text(editor, height=4, wrap="word", bg="#151f36", fg="#e8edff", insertbackground="white", relief="flat")
        self.content_box.grid(row=2, column=1, sticky="ew", padx=8, pady=4)
        editor.columnconfigure(1, weight=1)
        ttk.Button(editor, text="Save knowledge", command=self.save).grid(row=3, column=1, sticky="e", padx=8, pady=(6, 0))

        searchbar = ttk.Frame(root)
        searchbar.pack(fill="x", pady=(0, 8))
        ttk.Label(searchbar, text="Search").pack(side="left")
        self.query_var = tk.StringVar()
        entry = ttk.Entry(searchbar, textvariable=self.query_var)
        entry.pack(side="left", fill="x", expand=True, padx=8)
        entry.bind("<Return>", lambda _event: self.refresh())
        ttk.Button(searchbar, text="Search", command=self.refresh).pack(side="left")
        ttk.Button(searchbar, text="Show all", command=self.show_all).pack(side="left", padx=(6, 0))

        columns = ("title", "source", "created")
        self.table = ttk.Treeview(root, columns=columns, show="headings")
        self.table.heading("title", text="TITLE")
        self.table.heading("source", text="SOURCE")
        self.table.heading("created", text="ADDED")
        self.table.column("title", width=430)
        self.table.column("source", width=210)
        self.table.column("created", width=150)
        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.show_selected)

        self.preview = tk.Text(root, height=5, wrap="word", bg="#111a2e", fg="#cbd6f6", relief="flat", state="disabled")
        self.preview.pack(fill="x", pady=(10, 0))
        self.status = ttk.Label(root, text="Starting local database…")
        self.status.pack(anchor="w", pady=(8, 0))

    def save(self):
        try:
            fact_id = self.store.add_fact(
                self.title_var.get(), self.content_box.get("1.0", "end").strip(), self.source_var.get()
            )
        except ValueError as error:
            messagebox.showwarning("Missing information", str(error))
            return
        self.title_var.set("")
        self.source_var.set("")
        self.content_box.delete("1.0", "end")
        self.query_var.set("")
        self.refresh()
        self.status.configure(text=f"Saved knowledge item #{fact_id} locally.")

    def refresh(self):
        for item in self.table.get_children():
            self.table.delete(item)
        results = self.store.search(self.query_var.get())
        for row in results:
            self.table.insert("", "end", iid=str(row["id"]), values=(
                row["title"], row["source"] or "—", row["created_at"]
            ))
        self.status.configure(text=f"{len(results)} shown  •  {self.store.count()} knowledge items stored locally")

    def show_all(self):
        self.query_var.set("")
        self.refresh()

    def show_selected(self, _event=None):
        selection = self.table.selection()
        if not selection:
            return
        row_id = int(selection[0])
        row = next((r for r in self.store.recent(10000) if r["id"] == row_id), None)
        if row:
            self.preview.configure(state="normal")
            self.preview.delete("1.0", "end")
            self.preview.insert("1.0", f'{row["title"]}\n\n{row["content"]}\n\nSource: {row["source"] or "Not specified"}')
            self.preview.configure(state="disabled")


if __name__ == "__main__":
    FusionKnowledgeApp().mainloop()
