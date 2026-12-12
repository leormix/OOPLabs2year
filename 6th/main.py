import tkinter as tk
from tkinter import messagebox
import subprocess
import time
import socket


class FinalApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.initialized = True 
        self.title("Main window")
        self.geometry("500x400")

        tk.Label(self, text="N").grid(row=0)
        tk.Label(self, text="MIN").grid(row=1)
        tk.Label(self, text="MAX").grid(row=2)

        self.n_field = tk.Entry(self)
        self.min_field = tk.Entry(self)
        self.max_field = tk.Entry(self)

        self.n_field.grid(row = 0, column= 1)
        self.min_field.grid(row = 1, column= 1)
        self.max_field.grid(row = 2, column= 1)

        yes_button = tk.Button(text="Yes", width=5, height=2, background='white', command=self.start_process)
        yes_button.grid(row=3, column= 0)

        self.processes = []

        self.protocol('WM_DELETE_WINDOW', self.on_closing)


    def send_tcp_signal(self, port, payload=b"UPDATE"):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(0.5) 
                s.connect(("127.0.0.1", port)) 
                s.sendall(payload)           
        except ConnectionRefusedError:
            pass 

    def start_process(self):
        try:

            n_val = int(self.n_field.get())
            min_val = float(self.min_field.get())
            max_val = float(self.max_field.get())
            
            if n_val <= 0:
                messagebox.showerror("Error", "N must be > 0!")
                return
            if min_val > max_val:
                messagebox.showerror("Error", "Min cant be more than min!")
                return
            
        except ValueError:
            messagebox.showerror("Error", "Please enter the correct numbers")
            return

        self.clipboard_clear()
        self.clipboard_append(f"{n_val} {min_val} {max_val}")
        self.update()

        self.processes = [p for p in self.processes if p.poll() is None]

        if len(self.processes) >= 2:
            payload = f"UPDATE {n_val} {min_val} {max_val}".encode("utf-8")
            self.send_tcp_signal(9999, payload) 
            self.send_tcp_signal(9998, b"UPDATE") 
            return 


        p2 = subprocess.Popen(["python", "object2.py"])
        self.processes.append(p2)
        time.sleep(1)
        p3 = subprocess.Popen(["python", "object3.py"])
        self.processes.append(p3)

        try:
            print(f"Data sent: n={n_val}, min={min_val}, max={max_val}")
        except:
            print('Somethig wrond')

    def on_closing(self):
        for p in self.processes:
            try:
                if p.poll() is None:
                    p.terminate()
            except Exception:
                pass

        self.destroy()



if __name__ == "__main__":
    app = FinalApp()
    app.mainloop()