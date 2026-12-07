import tkinter as tk
import random 
from tkinter import messagebox


def main():
    root = tk.Tk()
    root.title('Object 2')
    root.geometry("500x400")

    try:
        clip_data = root.clipboard_get()
        parts = clip_data.split()
        n_val = int(parts[0])
        min_val = float(parts[1])
        max_val = float(parts[2])

    except Exception:
        messagebox.showerror("Error", "First run main.py")
        root.mainloop()
        return

    vector = [random.uniform(min_val, max_val) for _ in range (n_val)]

    vector_str = " ".join(str(round(num, 2)) for num in vector)
    root.clipboard_clear()
    root.clipboard_append(vector_str)


    root.update()

    tk.Label(root, text=f"Vector with {n_val} numbers in diapasoon [{min_val}, {max_val}:").pack(pady=10)
    text_area = tk.Text(root)
    text_area.pack()

    cols = 5

    for i, num in enumerate(vector):
        text_area.insert(tk.END, f"{num:8.2f} ")
        if (i + 1) % cols == 0:
            text_area.insert(tk.END, "\n")

    text_area.config(state='disabled')
    
    root.mainloop()

if __name__ == "__main__":
    main()