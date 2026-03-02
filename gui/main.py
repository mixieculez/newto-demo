import json
import os
import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self):
        self.main_window = tk.Tk()
        self.main_window.title("Newto - A Simple To-Do List App")
        self.main_window.geometry("750x500")

        self.current_frame = None
        self.container = tk.Frame(self.main_window)
        self.container.pack(expand=True, fill="both")

        self.show_start()

    def show_start(self):
        frame = tk.Frame(self.main_window)
        frame.pack(expand=True, fill="both", padx=20, pady=20)

        tk.Label(frame, text="Task Name: ").pack()
        self.name_entry = tk.Entry(frame)
        self.name_entry.pack()

        tk.Label(frame, text="Task Description: ").pack()
        self.desc_entry = tk.Entry(frame)
        self.desc_entry.pack()

        tk.Button(frame, text="Add Task").pack()

    def run(self):
        self.main_window.mainloop()


if __name__ == "__main__":
    app = TodoApp()
    app.run()