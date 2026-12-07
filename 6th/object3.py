import tkinter as tk 
from tkinter import messagebox
import time

def main():
    root = tk.Tk()
    root.title('Object 3')
    root.geometry("500x400")

    vector = []

    for _ in range (10):

        try:
            clip_data = root.clipboard_get()
            parts = clip_data.split()

            if len(parts) == 3:
                time.sleep(0.5)
                root.update()
                continue

            vector = [float(x) for x in parts]
            break

        except Exception:
            time.sleep(0.5)
            root.update()


    sorted_vector = sorted(vector)

    


    root.update()

    tk.Label(root, text=f"sorted vector: ({len(sorted_vector)})").pack(pady=10)
    text_area = tk.Text(root)
    text_area.pack()

    cols = 5

    for i, num in enumerate(sorted_vector):
        text_area.insert(tk.END, f"{num:8.2f} ")
        if (i + 1) % cols == 0:
            text_area.insert(tk.END, "\n")

    text_area.config(state='disabled')
    
    root.mainloop()

if __name__ == "__main__":
    main()