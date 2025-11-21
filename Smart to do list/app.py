import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime
from dataclasses import dataclass

@dataclass
class Task:
    name: str
    priority: str
    due_date: str

    def __str__(self):
        return f"[{self.priority}] {self.name} (Due: {self.due_date})"

class SmartToDoList:
    def __init__(self, root):  # Correct constructor
        self.root = root
        self.root.title("Smart To-Do List")
        self.tasks = []

        # Task Input Fields
        self.task_input = tk.Entry(root, width=25)
        self.task_input.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(root, text="Task:").grid(row=0, column=0)

        self.priority_input = ttk.Combobox(root, values=["High", "Medium", "Low"], state="readonly")
        self.priority_input.grid(row=0, column=3, padx=5, pady=5)
        self.priority_input.current(1)
        tk.Label(root, text="Priority:").grid(row=0, column=2)

        self.due_date_input = tk.Entry(root, width=12)
        self.due_date_input.grid(row=0, column=5, padx=5, pady=5)
        tk.Label(root, text="Due Date (YYYY-MM-DD):").grid(row=0, column=4)

        # Buttons
        tk.Button(root, text="Add", command=self.add_task, bg="#4CAF50", fg="white").grid(row=1, column=1, pady=5)
        tk.Button(root, text="Edit", command=self.edit_task, bg="#2196F3", fg="white").grid(row=1, column=2, pady=5)
        tk.Button(root, text="Delete", command=self.delete_task, bg="#f44336", fg="white").grid(row=1, column=3, pady=5)

        # Task List
        self.task_listbox = tk.Listbox(root, width=70, height=15)
        self.task_listbox.grid(row=2, column=0, columnspan=6, padx=10, pady=10)

    def add_task(self):
        name = self.task_input.get().strip()
        priority = self.priority_input.get()
        due_date = self.due_date_input.get().strip()

        if not name:
            messagebox.showerror("Input Error", "Task name cannot be empty.")
            return

        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid date (YYYY-MM-DD).")
            return

        new_task = Task(name, priority, due_date)
        self.tasks.append(new_task)
        self.update_task_list()
        self.clear_inputs()

    def edit_task(self):
        index = self.task_listbox.curselection()
        if not index:
            return
        i = index[0]
        task = self.tasks[i]
        self.task_input.delete(0, tk.END)
        self.task_input.insert(0, task.name)
        self.priority_input.set(task.priority)
        self.due_date_input.delete(0, tk.END)
        self.due_date_input.insert(0, task.due_date)
        del self.tasks[i]
        self.update_task_list()

    def delete_task(self):
        index = self.task_listbox.curselection()
        if not index:
            return
        i = index[0]
        if messagebox.askyesno("Delete Task", "Are you sure you want to delete this task?"):
            del self.tasks[i]
            self.update_task_list()

    def update_task_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, str(task))

    def clear_inputs(self):
        self.task_input.delete(0, tk.END)
        self.priority_input.current(1)
        self.due_date_input.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = SmartToDoList(root)
    root.mainloop()

