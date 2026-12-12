import tkinter as tk
import random 
import socket
from tkinter import messagebox
import threading
import time


def main():
    root = tk.Tk()
    root.title('Object 2')
    root.geometry("500x400")

    label = tk.Label(root, text="")
    label.pack(pady=10)
    text_area = tk.Text(root)
    text_area.pack()

    def render_vector(vector, n_val, min_val, max_val):
        text_area.config(state='normal')
        text_area.delete(1.0, tk.END)
        label.config(text=f"Vector with {n_val} numbers in diapasoon [{min_val}, {max_val}]:")

        cols = 5
        for i, num in enumerate(vector):
            text_area.insert(tk.END, f"{num:8.2f} ")
            if (i + 1) % cols == 0:
                text_area.insert(tk.END, "\n")
        text_area.config(state='disabled')

    def generate_and_publish(n_val, min_val, max_val):
        vector = [random.uniform(min_val, max_val) for _ in range(n_val)]
        vector_str = " ".join(str(round(num, 2)) for num in vector)
        root.clipboard_clear()
        root.clipboard_append(vector_str)
        root.update()
        render_vector(vector, n_val, min_val, max_val)

    def handle_update_command(message: str):
        parts = message.split()
        if len(parts) == 4 and parts[0] == "UPDATE":
            n_val = int(parts[1])
            min_val = float(parts[2])
            max_val = float(parts[3])
            generate_and_publish(n_val, min_val, max_val)
            return

        try:
            clip_data = root.clipboard_get()
            c_parts = clip_data.split()
            if len(c_parts) == 3:
                n_val = int(c_parts[0])
                min_val = float(c_parts[1])
                max_val = float(c_parts[2])
                generate_and_publish(n_val, min_val, max_val)
        except Exception as e:
            print("Error reading clipboard:", e)

    n_val = min_val = max_val = None
    for _ in range(10):
        try:
            clip_data = root.clipboard_get()
            parts = clip_data.split()
            if len(parts) >= 3:
                n_val = int(parts[0])
                min_val = float(parts[1])
                max_val = float(parts[2])
                break
        except Exception:
            pass
        time.sleep(0.2)
        root.update()

    if n_val is None:
        messagebox.showerror("Error", "First run main.py")
    else:
        generate_and_publish(n_val, min_val, max_val)
    
    def tcp_server():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind(("127.0.0.1", 9999))
            server.listen()
            
            while True:
                try:
                    conn, addr = server.accept() 
                    with conn:
                        data = conn.recv(1024)
                        if data:
                            msg = data.decode("utf-8", errors="ignore")
                            if msg.startswith("UPDATE"):
                                root.after(0, lambda m=msg: handle_update_command(m))
                except Exception:
                    break

    threading.Thread(target=tcp_server, daemon=True).start()
    
    root.mainloop()

if __name__ == "__main__":
    main()