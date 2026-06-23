import tkinter as tk
from tkinter import messagebox

# --- Functions to handle task operations ---

def add_task():
    """Gets the task from the entry box and adds it to the list."""
    task = task_entry.get()
    if task != "":
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END) # Clear the entry box
    else:
        messagebox.showwarning("Warning", "You must enter a task.")

def delete_task():
    """Removes the selected task from the list."""
    try:
        selected_task_index = task_listbox.curselection()[0]
        task_listbox.delete(selected_task_index)
    except IndexError:
        messagebox.showwarning("Warning", "You must select a task to delete.")

def mark_done():
    """Updates the selected task to show it is completed."""
    try:
        selected_task_index = task_listbox.curselection()[0]
        task = task_listbox.get(selected_task_index)
        
        # Prevent appending "(Done)" multiple times
        if not task.endswith("(Done)"):
            task_listbox.delete(selected_task_index)
            task_listbox.insert(selected_task_index, f"{task} (Done)")
            # Optional: Change color of completed items
            task_listbox.itemconfig(selected_task_index, {'fg': 'gray'})
    except IndexError:
        messagebox.showwarning("Warning", "You must select a task to mark as done.")

# --- Setting up the Main GUI Window ---

root = tk.Tk()
root.title("My To-Do List")
root.geometry("350x450")
root.config(bg="#f4f4f4")

# Title Label
title_label = tk.Label(root, text="Daily Tasks", font=("Helvetica", 18, "bold"), bg="#f4f4f4")
title_label.pack(pady=15)

# Input Field (Entry)
task_entry = tk.Entry(root, font=("Helvetica", 12), width=25)
task_entry.pack(pady=10)

# Add Task Button
add_button = tk.Button(root, text="Add Task", bg="#4CAF50", fg="white", font=("Helvetica", 10, "bold"), command=add_task)
add_button.pack(pady=5)

# Listbox to display tasks
task_listbox = tk.Listbox(root, font=("Helvetica", 12), width=30, height=10, selectbackground="#cccccc")
task_listbox.pack(pady=10)

# Mark as Done Button
done_button = tk.Button(root, text="Mark as Done", bg="#2196F3", fg="white", font=("Helvetica", 10, "bold"), command=mark_done)
done_button.pack(pady=5)

# Delete Task Button
delete_button = tk.Button(root, text="Delete Task", bg="#f44336", fg="white", font=("Helvetica", 10, "bold"), command=delete_task)
delete_button.pack(pady=5)

# Run the application loop
root.mainloop()