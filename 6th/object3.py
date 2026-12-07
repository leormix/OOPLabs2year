import tkinter as tk

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Object 2 - Generator")
    root.geometry("300x200")
    
    # Просто напишемо текст, щоб перевірити, що воно працює
    tk.Label(root, text="Я Object2! Я запустився!", font=("Arial", 14)).pack(pady=50)
    
    root.mainloop()