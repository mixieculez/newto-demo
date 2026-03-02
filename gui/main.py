import tkinter as tk
import requests
from tkinter import messagebox

BASE_URL = "http://127.0.0.1:5000"

class TodoApp:
    def __init__(self):
        self.main_window = tk.Tk()
        self.main_window.title("Newto - A Simple To-Do List App")
        self.main_window.geometry("750x600")

        # Container for the input of todo
        self.input_frame = tk.Frame(self.main_window, pady=10)
        self.input_frame.pack(fill=tk.X)

        tk.Label(self.input_frame, text="Task Name:").pack(side=tk.LEFT, padx=5)
        self.name_entry = tk.Entry(self.input_frame)
        self.name_entry.pack(side=tk.LEFT, padx=5)

        tk.Button(self.input_frame, text="Add Task", command=self.add_task).pack(side=tk.LEFT, padx=5)

        # Container for list
        self.list_frame = tk.LabelFrame(self.main_window, text="My Tasks", padx=10, pady=10)
        self.list_frame.pack(expand=True, fill="both", padx=20, pady=20)

        self.canvas = tk.Canvas(self.list_frame)
        self.scrollbar = tk.Scrollbar(self.list_frame, orient="vertical", command=self.canvas.yview)
        self.task_container = tk.Frame(self.canvas)

        self.task_container.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.task_container, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side=tk.LEFT, fill="both", expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Sample data


        self.refresh_list()

    def refresh_list(self):
        # Clear the current list widgets first
        try:
            tasks = requests.get(url=f"{BASE_URL}/todos")
            tasks.raise_for_status()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch tasks: {e}")
            return
        for widget in self.task_container.winfo_children():
            widget.destroy()

        for task in tasks.json():
            row = tk.Frame(self.task_container, pady=5)
            row.pack(fill=tk.X, expand=True)

            # Checkbutton with existing done state
            done_var = tk.BooleanVar(value=task.get('done', False))
            tk.Checkbutton(row, variable=done_var, command=lambda task_id=task['id'], var=done_var: self.mark_done(task_id, var.get())).pack(side=tk.LEFT)

            # Task Name Label
            tk.Label(row, text=task['name'], font=("Arial", 12, "bold"), width=25, anchor="w").pack(side=tk.LEFT)

            # Inline Delete Button
            tk.Button(row, text="Delete", fg="red", command=lambda t=task['id']: self.delete_task(t)).pack(
                side=tk.RIGHT)

    def delete_task(self, task_id):
        print(f"Deleting task ID: {task_id}")
        try:
            response = requests.delete(url=f"{BASE_URL}/todos/{task_id}")
            response.raise_for_status()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete task: {e}")
            return
        self.refresh_list()

    def mark_done(self, task_id, done):
        try:
            response = requests.put(url=f"{BASE_URL}/todos/{task_id}", json={"done": done})
            response.raise_for_status()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update task: {e}")
            return
        self.refresh_list()

    def add_task(self):
        try:
            response = requests.post(url=f"{BASE_URL}/todos", json={"name": self.name_entry.get()})
            response.raise_for_status()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add task: {e}")
            return
        self.name_entry.delete(0, tk.END)
        self.refresh_list()


    def run(self):
        self.main_window.mainloop()


if __name__ == "__main__":
    app = TodoApp()
    app.run()