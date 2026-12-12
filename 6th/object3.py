import tkinter as tk 
from tkinter import messagebox
import time
import socket
import threading

def main():
    root = tk.Tk()
    root.title('Object 3')
    root.geometry("500x400")

    label = tk.Label(root, text="")
    label.pack(pady=10)
    text_area = tk.Text(root)
    text_area.pack()

    def read_sort_and_draw():
        try:
            clip_data = root.clipboard_get()
            parts = clip_data.split()
            
            if len(parts) == 3:
                return

            vector = [float(x) for x in parts]
            sorted_vector = sorted(vector)
            
            text_area.config(state='normal')
            text_area.delete(1.0, tk.END)
            label.config(text=f"Sorted vector ({len(sorted_vector)} numbers):")
            
            cols = 5
            for i, num in enumerate(sorted_vector):
                text_area.insert(tk.END, f"{num:8.2f} ")
                if (i + 1) % cols == 0:
                    text_area.insert(tk.END, "\n")
            text_area.config(state='disabled')
        except Exception as e:
            print("Error:", e)

    for _ in range(10):
        try:
            clip_data = root.clipboard_get()
            parts = clip_data.split()
            if len(parts) == 3:
                time.sleep(0.5)
                root.update()
                continue
            break
        except Exception:
            time.sleep(0.5)
            root.update()

    read_sort_and_draw()

    def tcp_server():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind(("127.0.0.1", 9998)) 
            server.listen()
            
            while True:
                try:
                    conn, addr = server.accept()
                    with conn:
                        data = conn.recv(1024)
                        if data == b"UPDATE":
                            root.after(200, read_sort_and_draw)
                except Exception:
                    break

    threading.Thread(target=tcp_server, daemon=True).start()

    root.mainloop()

if __name__ == "__main__":
    main()