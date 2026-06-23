import tkinter as tk
from tkinter import ttk, messagebox

# --- Data Storage ---
# We will use a list of dictionaries to store contacts in memory
contacts = []

# --- Functions ---

def clear_entries():
    """Clears all input fields."""
    name_var.set("")
    phone_var.set("")
    email_var.set("")
    address_var.set("")

def add_contact():
    """Adds a new contact to the list and updates the table."""
    name = name_var.get().strip()
    phone = phone_var.get().strip()
    email = email_var.get().strip()
    address = address_var.get().strip()

    if not name or not phone:
        messagebox.showwarning("Input Error", "Name and Phone Number are required fields!")
        return

    # Check if contact already exists
    for contact in contacts:
        if contact['phone'] == phone:
            messagebox.showerror("Error", "A contact with this phone number already exists.")
            return

    contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    refresh_table(contacts)
    clear_entries()
    messagebox.showinfo("Success", "Contact added successfully!")

def populate_inputs_from_selection(event):
    """Fills the entry fields with the data of the selected row."""
    selected_item = tree.focus()
    if selected_item:
        values = tree.item(selected_item, 'values')
        name_var.set(values[0])
        phone_var.set(values[1])
        email_var.set(values[2])
        address_var.set(values[3])

def update_contact():
    """Updates the selected contact's details."""
    selected_item = tree.focus()
    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select a contact from the list to update.")
        return

    old_phone = tree.item(selected_item, 'values')[1] # Use phone as unique identifier
    
    # Find and update the dictionary in our list
    for contact in contacts:
        if contact['phone'] == old_phone:
            contact['name'] = name_var.get()
            contact['phone'] = phone_var.get()
            contact['email'] = email_var.get()
            contact['address'] = address_var.get()
            break

    refresh_table(contacts)
    clear_entries()
    messagebox.showinfo("Success", "Contact updated successfully!")

def delete_contact():
    """Deletes the selected contact."""
    selected_item = tree.focus()
    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select a contact from the list to delete.")
        return

    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this contact?")
    if confirm:
        phone_to_delete = tree.item(selected_item, 'values')[1]
        
        global contacts
        contacts = [c for c in contacts if c['phone'] != phone_to_delete]
        
        refresh_table(contacts)
        clear_entries()

def search_contact():
    """Filters the table based on the search query (Name or Phone)."""
    query = search_var.get().lower().strip()
    filtered_contacts = []
    
    for contact in contacts:
        if query in contact['name'].lower() or query in contact['phone']:
            filtered_contacts.append(contact)
            
    refresh_table(filtered_contacts)

def refresh_table(data_list):
    """Clears the current table and inserts the provided data."""
    for item in tree.get_children():
        tree.delete(item)
    for contact in data_list:
        tree.insert('', tk.END, values=(contact['name'], contact['phone'], contact['email'], contact['address']))


# --- GUI Setup ---

root = tk.Tk()
root.title("My Contact Book")
root.geometry("700x550")
root.config(bg="#f4f4f4")

# Variables for entry fields
name_var = tk.StringVar()
phone_var = tk.StringVar()
email_var = tk.StringVar()
address_var = tk.StringVar()
search_var = tk.StringVar()

# --- Top Frame: Input Fields ---
input_frame = tk.Frame(root, bg="#f4f4f4", pady=10)
input_frame.pack(fill=tk.X, padx=20)

tk.Label(input_frame, text="Name:", bg="#f4f4f4", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky=tk.W, pady=5)
tk.Entry(input_frame, textvariable=name_var, width=30).grid(row=0, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Phone:", bg="#f4f4f4", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky=tk.W, pady=5)
tk.Entry(input_frame, textvariable=phone_var, width=30).grid(row=1, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Email:", bg="#f4f4f4", font=("Arial", 10, "bold")).grid(row=0, column=2, sticky=tk.W, pady=5, padx=(20,0))
tk.Entry(input_frame, textvariable=email_var, width=30).grid(row=0, column=3, padx=10, pady=5)

tk.Label(input_frame, text="Address:", bg="#f4f4f4", font=("Arial", 10, "bold")).grid(row=1, column=2, sticky=tk.W, pady=5, padx=(20,0))
tk.Entry(input_frame, textvariable=address_var, width=30).grid(row=1, column=3, padx=10, pady=5)

# --- Middle Frame: Action Buttons ---
btn_frame = tk.Frame(root, bg="#f4f4f4", pady=10)
btn_frame.pack(fill=tk.X, padx=20)

tk.Button(btn_frame, text="Add Contact", bg="#4CAF50", fg="white", width=12, command=add_contact).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Update Selected", bg="#FF9800", fg="white", width=15, command=update_contact).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Delete Selected", bg="#F44336", fg="white", width=15, command=delete_contact).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Clear Fields", bg="#9E9E9E", fg="white", width=12, command=clear_entries).pack(side=tk.LEFT, padx=5)

# --- Search Frame ---
search_frame = tk.Frame(root, bg="#f4f4f4", pady=10)
search_frame.pack(fill=tk.X, padx=20)

tk.Label(search_frame, text="Search (Name/Phone):", bg="#f4f4f4", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
tk.Entry(search_frame, textvariable=search_var, width=30).pack(side=tk.LEFT, padx=10)
tk.Button(search_frame, text="Search", bg="#2196F3", fg="white", command=search_contact).pack(side=tk.LEFT, padx=5)
tk.Button(search_frame, text="Show All", bg="#607D8B", fg="white", command=lambda: [search_var.set(""), refresh_table(contacts)]).pack(side=tk.LEFT, padx=5)

# --- Bottom Frame: Contact List (Treeview) ---
list_frame = tk.Frame(root, pady=10)
list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

columns = ('Name', 'Phone', 'Email', 'Address')
tree = ttk.Treeview(list_frame, columns=columns, show='headings')

# Define Headings
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150, anchor=tk.W)

# Add a scrollbar
scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Bind the selection event to populate the input fields
tree.bind('<ButtonRelease-1>', populate_inputs_from_selection)

# Run the app
root.mainloop()