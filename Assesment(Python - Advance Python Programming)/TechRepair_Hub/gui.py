import tkinter as tk
from tkinter import messagebox

from billing import generate_invoice
from database import (
    add_customer,
    add_repair,
    get_all_repairs,
    get_customers,
    get_repairs,
    update_repair_status
)
from reports import search_by_status

# ================= GLOBAL STATE =================
current_role = "technician"
customer_menu = None
repair_menu = None

# ================= ROLE FUNCTIONS =================
def admin_panel():
    global current_role
    current_role = "admin"
    role_label.config(text="Current Role: Admin")
    messagebox.showinfo("Role Changed", "Logged in as Admin")


def technician_panel():
    global current_role
    current_role = "technician"
    role_label.config(text="Current Role: Technician")
    messagebox.showinfo("Role Changed", "Logged in as Technician")

# ================= BILLING =================
def generate_bill():
    try:
        name = name_entry.get()
        service = float(service_entry.get())
        parts = float(parts_entry.get())

        if not name:
            raise ValueError("Customer name required")

        total = generate_invoice(service, parts, name)
        messagebox.showinfo("Invoice", f"Total Amount: ₹{total}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ================= LOAD CUSTOMER DROPDOWN =================
def load_customers():
    global customer_menu

    customers = get_customers()
    customer_list = [f"{c[0]} - {c[1]}" for c in customers]

    if customer_menu:
        customer_menu.destroy()

    if customer_list:
        customer_var.set(customer_list[0])
        customer_menu = tk.OptionMenu(
            root,
            customer_var,
            customer_list[0],
            *customer_list
        )
        customer_menu.pack()
    else:
        customer_menu = tk.Label(root, text="No customers available")
        customer_menu.pack()

# ================= LOAD REPAIR DROPDOWN =================
def load_repairs():
    global repair_menu

    repairs = get_repairs()
    repair_list = [f"{r[0]} - {r[1]} ({r[2]})" for r in repairs]

    # Clear previous widgets inside frame
    for widget in repair_frame.winfo_children():
        widget.destroy()

    if repair_list:
        repair_var.set(repair_list[0])

        repair_menu = tk.OptionMenu(
            repair_frame,
            repair_var,
            repair_list[0],
            *repair_list
        )
        repair_menu.pack()
    else:
        tk.Label(repair_frame, text="No repairs available").pack()

# ================= DATABASE OPERATIONS =================
def save_customer():
    try:
        if current_role != "admin":
            raise PermissionError("Only Admin can add customers")

        name = name_entry.get()
        phone = phone_entry.get()

        if not name or not phone:
            raise ValueError("All fields required")

        add_customer(name, phone)
        messagebox.showinfo("Success", "Customer saved successfully")

        load_customers()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def save_repair():
    try:
        if not customer_var.get():
            raise ValueError("Select a customer")

        customer_id = int(customer_var.get().split(" - ")[0])

        device = device_entry.get()
        issue = issue_entry.get()
        tech = technician_entry.get()

        if not device or not issue or not tech:
            raise ValueError("All fields required")

        add_repair(customer_id, device, issue, "Pending", tech)
        messagebox.showinfo("Success", "Repair saved successfully")

        load_repairs()

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ================= UPDATE REPAIR STATUS =================
def update_status():
    try:
        if current_role != "technician":
            raise PermissionError("Only Technician can update status")

        repair_id = int(repair_var.get().split(" - ")[0])
        new_status = status_var.get()

        update_repair_status(repair_id, new_status)
        messagebox.showinfo("Success", "Status updated successfully")

        load_repairs()

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ================= REGEX SEARCH =================
def search_repairs_gui():
    keyword = search_entry.get()

    if not keyword:
        messagebox.showerror("Error", "Enter search keyword")
        return

    repairs = get_all_repairs()
    result = search_by_status(repairs, keyword)

    if result:
        messagebox.showinfo("Search Results", "\n".join(result))
    else:
        messagebox.showinfo("Search Results", "No matching repairs found")

# ================= GUI SETUP =================
root = tk.Tk()
root.title("RepairMate")
root.geometry("420x720")

# ================= ROLE SECTION =================
role_label = tk.Label(root, text="Current Role: Technician",
                      fg="blue", font=("Arial", 10, "bold"))
role_label.pack(pady=5)

tk.Button(root, text="Admin Login", command=admin_panel).pack()
tk.Button(root, text="Technician Login", command=technician_panel).pack()

# ================= CUSTOMER SECTION =================
tk.Label(root, text="Customer Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Phone").pack()
phone_entry = tk.Entry(root)
phone_entry.pack()

tk.Button(root, text="Save Customer", command=save_customer).pack(pady=5)

# ================= CUSTOMER SELECTION =================
tk.Label(root, text="Select Customer").pack()
customer_var = tk.StringVar()
load_customers()

# ================= DEVICE / REPAIR SECTION =================
tk.Label(root, text="Device Model").pack()
device_entry = tk.Entry(root)
device_entry.pack()

tk.Label(root, text="Issue").pack()
issue_entry = tk.Entry(root)
issue_entry.pack()

tk.Label(root, text="Technician Name").pack()
technician_entry = tk.Entry(root)
technician_entry.pack()

tk.Button(root, text="Save Repair", command=save_repair).pack(pady=5)

# ================= REPAIR STATUS SECTION =================
tk.Label(root, text="Select Repair").pack()

repair_var = tk.StringVar()
repair_frame = tk.Frame(root)
repair_frame.pack()

load_repairs()


tk.Label(root, text="Update Status").pack()
status_var = tk.StringVar(value="In Progress")

tk.OptionMenu(root, status_var, "In Progress", "Completed").pack()
tk.Button(root, text="Update Repair Status", command=update_status).pack(pady=5)

# ================= BILLING SECTION =================
tk.Label(root, text="Service Cost").pack()
service_entry = tk.Entry(root)
service_entry.pack()

tk.Label(root, text="Parts Cost").pack()
parts_entry = tk.Entry(root)
parts_entry.pack()

tk.Button(root, text="Generate Invoice", command=generate_bill).pack(pady=5)

# ================= SEARCH / REPORTS =================
tk.Label(root, text="Search by Status / Model").pack()
search_entry = tk.Entry(root)
search_entry.pack()

tk.Button(root, text="Search Repairs", command=search_repairs_gui).pack(pady=10)

# ================= START APP =================
root.mainloop()
