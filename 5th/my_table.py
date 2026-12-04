import tkinter as tk
from tkinter import ttk

class MyTable(tk.Toplevel):
    def __init__(self, master, shapes, on_select_callback, on_delete_callback):
        super().__init__(master)
        self.title("Object Table")
        self.geometry("400x300")
        
        self.shapes = shapes
        self.on_select_callback = on_select_callback
        self.on_delete_callback = on_delete_callback

        self.tree = ttk.Treeview(self, columns=("type", "coords"), show="headings")
        self.tree.heading("type", text="Тип об'єкта")
        self.tree.heading("coords", text="Координати")
        self.tree.column("type", width=120)
        self.tree.column("coords", width=200)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.btn_delete = tk.Button(self, text="Видалити обраний об'єкт", command=self.delete_selected)
        self.btn_delete.pack(pady=5)

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        self.refresh_data()

    def refresh_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for i, shape in enumerate(self.shapes):
            coords_str = f"({shape.x1}, {shape.y1}) - ({shape.x2}, {shape.y2})"
            self.tree.insert("", "end", iid=str(i), values=(shape.__class__.__name__, coords_str))

    def on_row_select(self, event):
        selected = self.tree.selection()
        if selected:
            self.on_select_callback(int(selected[0]))

    def delete_selected(self):
        selected = self.tree.selection()
        if selected:
            self.on_delete_callback(int(selected[0]))
            self.refresh_data()