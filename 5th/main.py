import math
import tkinter as tk
from tkinter import messagebox
from shapes import PointShape, LineShape, RectangleShape, EllipseShape, LineWithCircles, CubeFrame
from my_table import MyTable
from tkinter import filedialog


TOOLS = [
    ("PointShape", "Крапка"),
    ("LineShape", "Лінія"),
    ("RectangleShape", "Прямокутник"),
    ("EllipseShape", "Еліпс"),
    ("CubeFrame", "Куб"),
    ("LineWithCircles", "Лінія з кружками")
]

SHAPE_CLASSES = {
    "LineShape": LineShape,
    "RectangleShape": RectangleShape,
    "EllipseShape": EllipseShape,
    "LineWithCircles": LineWithCircles,
    "CubeFrame": CubeFrame,
    "PointShape": PointShape
}


def make_icon(kind, size=24):
    img = tk.PhotoImage(width=size, height=size)

    def px(x, y):
        for dx in (0, 1):
            for dy in (0, 1):
                if 0 <= x + dx < size and 0 <= y + dy < size:
                    img.put("black", (x + dx, y + dy))

    lo, hi = 4, size - 6

    if kind == "PointShape":
        c = size // 2
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx * dx + dy * dy <= 9:
                    img.put("black", (c + dx, c + dy))

    elif kind == "LineShape":
        steps = hi - lo
        for i in range(steps + 1):
            px(lo + i, hi - i)

    elif kind == "RectangleShape":
        for x in range(lo, hi + 1):
            px(x, lo + 2)
            px(x, hi - 2)
        for y in range(lo + 2, hi - 1):
            px(lo, y)
            px(hi, y)

    elif kind == "EllipseShape":
        cx = cy = (size - 2) / 2
        a, b = size / 2 - 3, size / 2 - 6
        for i in range(0, 720):
            t = math.radians(i / 2)
            px(round(cx + a * math.cos(t)), round(cy + b * math.sin(t)))

    elif kind == "LineWithCircles":
        # result = []
        steps = hi - lo
        for i in range(steps + 1):
            px(lo + i, hi - i)

        for dx in range(-2, 3):

            for dy in range(-2, 3):
                if dx * dx + dy * dy <= 4:
                    center_x = ((lo + dx) + (hi + dx)) // 2
                    center_y = ((hi + dy) + (lo + dy)) // 2
                    img.put("black", (lo + dx, hi + dy))
                    img.put("black", (center_x, center_y))
                    img.put("black", (hi + dx, lo + dy))

    elif kind == "CubeFrame":
        for x in range(lo, hi - 2):
            px(x, lo + 2)
            px(x, hi - 2)
        for y in range(lo + 2, hi - 1):
            px(lo, y)
            px(hi - 2, y)
        for i in range(3):
            px(lo + i + 2, lo + 2 - i)
            px(hi - 2 + i + 2, lo + 2 - i)
            px(hi - 2 + i + 2, hi - 2 - i)

    return img



class Tooltip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tip = None
        widget.bind("<Enter>", self.show)
        widget.bind("<Leave>", self.hide)

    def show(self, event):
        self.tip = tk.Toplevel(self.widget)
        self.tip.wm_overrideredirect(True)
        self.tip.geometry(f"+{event.x_root + 10}+{event.y_root + 10}")
        tk.Label(self.tip, text=self.text, bg="lightyellow",
                 relief=tk.SOLID, bd=1).pack()

    def hide(self, event):
        if self.tip:
            self.tip.destroy()
            self.tip = None


class MyEditor(tk.Tk):
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super (MyEditor, cls).__new__(cls)
        return cls._instance



    def __init__(self):
        if self.__dict__.get("initialized"):
            return
        super().__init__()
        self.initialized = True 
        self.title("Main window")
        self.geometry("500x400")

        self.highlighted_index = None

        self.current_tool = tk.StringVar(value="PointShape")
        self.shapes = []
        self.table_window = None

        self.start_x = None
        self.start_y = None
        self.current_rubber_shape = None

        self.icons = {}

        self.init_menu()

        self.init_toolbar()

        self.canvas = tk.Canvas(self, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_motion)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

        self.on_tool_changed()

    def init_menu(self):
        menubar = tk.Menu(self)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label='Exit', command=self.quit)
        menubar.add_cascade(label='File', menu=file_menu)
        file_menu.add_command(label='Зберегти у файл', command=self.save_to_file)
        file_menu.add_command(label='Завантажити з файлу', command=self.load_from_file)
        file_menu.add_separator()
        file_menu.add_command(label='Exit', command=self.quit)
        # menubar.add_cascade(label='File', menu=file_menu)

        objects_menu = tk.Menu(menubar, tearoff=0)

        for value, name in TOOLS:
            objects_menu.add_radiobutton(
                label=name,
                variable=self.current_tool,
                value=value,
                command=self.on_tool_changed
            )
        menubar.add_cascade(label='Objects', menu=objects_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)

        menubar.add_cascade(label="Help", menu=help_menu)

        view_menu = tk.Menu(menubar, tearoff=0)
        view_menu.add_command(label="View", command=self.show_table)
        menubar.add_cascade(label='Table', menu=view_menu)

        self.config(menu=menubar)

    def init_toolbar(self):
        toolbar = tk.Frame(self, bd=1, relief=tk.RAISED)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        for value, name in TOOLS:
            self.icons[value] = make_icon(value)

            btn = tk.Radiobutton(
                toolbar,
                image=self.icons[value],
                variable=self.current_tool,
                value=value,
                indicatoron=False,
                selectcolor="#cce4f7",
                padx=4,
                pady=4,
                command=self.on_tool_changed
            )
            btn.pack(side=tk.LEFT, padx=2, pady=2)
            Tooltip(btn, name)


# save_to _file
    def save_to_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt", 
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if not file_path:
            return

        try: 
            with open(file_path, 'w') as file:
                for shape in self.shapes:
                    class_name = shape.__class__.__name__

                    x1, x2, y1, y2 = shape.x1, shape.x2, shape.y1, shape.y2

                    file.write(f"{class_name} {x1} {y1} {x2} {y2}\n")

                messagebox.showinfo("Hooray", f"Objects Saved:\n{file_path}")

                    
        except Exception as e:
            messagebox.showerror(text=f"Error saving file: {str(e)}")


# load
    def load_from_file(self):
        file_path = filedialog.askopenfilename(
            title="Open file", 
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if not file_path:
            return  

        try:
            self.canvas.delete("all")
            self.shapes.clear()
            self.highlighted_index = None

            with open(file_path, 'r') as file:
                for line in file:
                    parts = line.strip().split()

                    if len(parts) == 5:
                        cls_name = parts[0]  
                        x1 = float(parts[1])
                        y1 = float(parts[2])
                        x2 = float(parts[3])
                        y2 = float(parts[4])

                        if cls_name in SHAPE_CLASSES:
                            shape_class = SHAPE_CLASSES[cls_name]

                            if cls_name == "PointShape":
                                shape = shape_class(x1, y1)
                            else:
                                shape = shape_class(x1, y1, x2, y2)

                            self.shapes.append(shape)
                            shape.show(self.canvas)

            if self.table_window is not None and self.table_window.winfo_exists():
                self.table_window.refresh_data()

            messagebox.showinfo("Hooray", f"File loadeded:\n{file_path}")

        except Exception as e:
            messagebox.showerror("Error", f"Cant find file:\n{str(e)}")

# TAble

    def show_table(self):
        if self.table_window is not None and self.table_window.winfo_exists():
            self.table_window.destroy()
            self.table_window = None

            return
            

        self.table_window = MyTable(
            self,
            self.shapes,
            on_select_callback=self.highlight_shape,
            on_delete_callback=self.delete_shape_from_table,
        )

# Highluight
 
    def highlight_shape(self, index):
        if self.highlighted_index is not None and self.highlighted_index < len(self.shapes):
            old_shape = self.shapes[self.highlighted_index]
            for item_id in old_shape.canvas_ids:
                self.canvas.delete(item_id)
            old_shape.canvas_ids = []
            old_shape.show(self.canvas)

        if 0 <= index < len(self.shapes):
            shape = self.shapes[index]
            for item_id in shape.canvas_ids:
                try:
                    self.canvas.itemconfig(item_id, width=3, outline="red")
                except tk.TclError:
                    self.canvas.itemconfig(item_id, width=3, fill="red")
            
            self.highlighted_index = index
        else:
            self.highlighted_index = None

# DElete

    def delete_shape_from_table(self, index):
        if 0 <= index < len(self.shapes):
            shape = self.shapes.pop(index)
            for item_id in shape.canvas_ids:
                self.canvas.delete(item_id)
            
            self.highlighted_index = None


    def delete_rubber(self):
        if self.current_rubber_shape:
            if isinstance(self.current_rubber_shape, list):
                for item in self.current_rubber_shape:
                    self.canvas.delete(item)
            else:
                self.canvas.delete(self.current_rubber_shape)
            self.current_rubber_shape = None

    def on_tool_changed(self):
        name = dict(TOOLS)[self.current_tool.get()]
        self.title(f"Lab4 - {name}")

    def show_about(self):
        messagebox.showinfo("Довідка", 'Лабка Намбер 4')

# ADD

    def add_shape_if_allowed(self, shape):
        if len(self.shapes) < 103:
            self.shapes.append(shape)
            shape.show(self.canvas)
            
            self.highlighted_index = None 
            
            if self.table_window is not None and self.table_window.winfo_exists():
                self.table_window.refresh_data()


# UPdated   

    def on_press(self, event):
        tool = self.current_tool.get()
        if tool == "PointShape":
            shape = PointShape(event.x, event.y)
            self.add_shape_if_allowed(shape)
        else:
            self.start_x = event.x
            self.start_y = event.y

# ------------------//

    def on_motion(self, event):
        tool = self.current_tool.get()
        if self.start_x is None:
            return

        self.delete_rubber()

        shape_class = SHAPE_CLASSES.get(tool)

        if shape_class:
            temp = shape_class(self.start_x, self.start_y, event.x, event.y)
            self.current_rubber_shape = temp.show(self.canvas, rubber=True)

    def on_release(self, event):
        tool = self.current_tool.get()

        if self.start_x is None:
            return

        shape = None

        shape_class = SHAPE_CLASSES.get(tool)
        if shape_class:
            shape = shape_class(self.start_x, self.start_y, event.x, event.y)

        self.delete_rubber()

        if shape:
            self.add_shape_if_allowed(shape)

        self.start_x = None
        self.start_y = None


# Updated

def main():
    editor = MyEditor()
    try:
        editor.mainloop()
    finally:
        try:
            editor.destroy()
        except tk.TclError:
            pass


if __name__ == "__main__":
    main()
