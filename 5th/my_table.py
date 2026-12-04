import tkinter as tk
from tkinter import ttk

class MyTable(tk.Toplevel):
    def __init__(self, master, shapes, on_select_callback, on_delete_callback):
        super().__init__(master)
        self.title("Object Table")
        self.geometry("400x300")

        self.shapes = shapes 
        self.on_select = on_select_callback
        self.on_delete = on_delete_callback

        
    def refresh_data(self):
        pass