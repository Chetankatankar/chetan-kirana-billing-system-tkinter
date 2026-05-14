# Tkinter is used to build powerful GUI application

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import os

#function for clear form when user add one product 
def clear_form():
    category_var.set("")
    entry_product.delete(0, tk.END)
    entry_quantity.delete(0, tk.END)
    entry_price.delete(0, tk.END)

#function for calculating total price
def calculate_total():
    total_amount = 0
    for row in bill_table.get_children():
        item = bill_table.item(row)['values']
        total_amount += float(item[3])
    total_label.config(text=f"Total: ₹ {total_amount:.2f}")

#function to add items in billing area
def add_to_bill():
    pname = entry_product.get()
    qty = entry_quantity.get()
    price = entry_price.get()

    if not (pname and qty and price):
        messagebox.showwarning("Input Error", "Please fill all product fields")
        return

    try:
        qty_text = qty.strip()
        qty_value = float(''.join([c for c in qty_text if c.isdigit() or c == '.']))
        price = float(price)
        total = qty_value * price
        bill_table.insert("", "end", values=(pname.center(20), qty_text.center(10), str(price).center(10), f"{total:.2f}".center(10)))
        calculate_total()
        clear_form()
    except:
        messagebox.showerror("Invalid Input", "Enter valid quantity (e.g., 2 kg) and price.")

#function to save bill in txt format
def save_bill_to_file(filename="bill.txt"):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("=== Chetan Kirana Bill ===\n")
        f.write(f"Date: {datetime.now().strftime('%d-%m-%Y')}   Time: {datetime.now().strftime('%I:%M:%S %p')}\n")
        f.write(f"Customer Name: {entry_name.get()}\n")
        f.write(f"Address: {entry_address.get()}\n")
        f.write(f"Mobile: {entry_mobile.get()}\n\n")
        f.write(f"{'Product':20}{'Qty':>5}{'Price':>10}{'Total':>10}\n")
        f.write("-"*50 + "\n")
        for row in bill_table.get_children():
            val = bill_table.item(row)['values']
            f.write(f"{val[0]:20}{val[1]:>5}{val[2]:>10}{val[3]:>10}\n")
        f.write("\n" + total_label.cget("text"))

#function to save bill 
def save_bill():
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        save_bill_to_file(file)
        messagebox.showinfo("Saved", f"Bill saved successfully at:\n{file}")

#function to print bill
def print_bill():
    save_bill_to_file("temp_bill.txt")
    try:
        os.startfile("temp_bill.txt", "print")
    except Exception as e:
        messagebox.showerror("Print Error", f"Could not print bill:\n{e}")

#function to share bill on whatsapp
def share_whatsapp():
    try:
        import pywhatkit
        mob = entry_mobile.get()
        if not mob:
            messagebox.showwarning("Mobile Missing", "Enter customer mobile number.")
            return
        bill = f"Bill for {entry_name.get()}:\n"
        for row in bill_table.get_children():
            val = bill_table.item(row)['values']
            bill += f"{val[0].strip()} - {val[1].strip()}x₹{val[2].strip()} = ₹{val[3].strip()}\n"
        bill += total_label.cget("text")
        pywhatkit.sendwhatmsg_instantly("+91" + mob, bill, wait_time=15)
    except ImportError:
        messagebox.showerror("Missing Package", "Please install pywhatkit: pip install pywhatkit")

#UI start from here!
root = tk.Tk()
root.title("Chetan Kirana Billing System")
root.geometry("1200x720")
root.config(bg="white")
                                     #here Frame works as a Container!!
#data and time heading
heading_frame = tk.Frame(root, bg="lightblue")
heading_frame.pack(fill=tk.X)

tk.Label(heading_frame, text="Welcome To Chetan Kirana & General Stores ✿", font=("Times New Roman", 18, "bold"), bg="lightblue", fg="darkgreen").pack(side=tk.LEFT, padx=10)
tk.Label(heading_frame, text=datetime.now().strftime("Date: %d-%m-%Y\nTime: %I:%M:%S %p"), font=("Arial", 11), bg="lightblue", fg="black").pack(side=tk.RIGHT, padx=20)

#Top section
top_frame = tk.Frame(root, bg="white")
top_frame.pack(fill=tk.X, padx=10, pady=10)

#Customer Details
customer_frame = tk.LabelFrame(top_frame, text="Customer Details", font=("Arial", 11, "bold"), bg="white")
customer_frame.pack(side=tk.LEFT, padx=(100, 0))
customer_frame.config(width=550, height=210)
customer_frame.pack_propagate(False)

tk.Label(customer_frame, text="Name:", bg="white", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_name = tk.Entry(customer_frame, width=30, font=("Arial", 11))
entry_name.grid(row=0, column=1, padx=5)  #lable and input for Name

tk.Label(customer_frame, text="Address:", bg="white", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_address = tk.Entry(customer_frame, width=30, font=("Arial", 11))
entry_address.grid(row=1, column=1, padx=5)

tk.Label(customer_frame, text="Mobile No:", bg="white", font=("Arial", 12)).grid(row=2, column=0, padx=5, pady=5, sticky="w")
entry_mobile = tk.Entry(customer_frame, width=30, font=("Arial", 11))
entry_mobile.grid(row=2, column=1, padx=5)

#Product Details
product_frame = tk.LabelFrame(top_frame, text="Product Details", font=("Arial", 11, "bold"), bg="white")
product_frame.pack(side=tk.RIGHT, padx=(0, 100))
product_frame.config(width=550, height=210)
product_frame.pack_propagate(False)

tk.Label(product_frame, text="Category:", bg="white", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5)
category_var = tk.StringVar()
category_combo = ttk.Combobox(product_frame, textvariable=category_var, width=27, font=("Arial", 11)) #Combobox is for to dropdown
category_combo['values'] = ["Grocery", "Cold Drink", "Dry Fruits", "Vegetables", "Snacks", "Biscuits", "Personal Care", "Cleaning Items", "Stationery", "Others"]
category_combo.set("Select Category")
category_combo.grid(row=0, column=1, padx=5)

tk.Label(product_frame, text="Product Name:", bg="white", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=5)
entry_product = tk.Entry(product_frame, width=30, font=("Arial", 11))
entry_product.grid(row=1, column=1, padx=5) #lable and input for product name

tk.Label(product_frame, text="Quantity:", bg="white", font=("Arial", 12)).grid(row=2, column=0, padx=5, pady=5)
entry_quantity = tk.Entry(product_frame, width=30, font=("Arial", 11))
entry_quantity.grid(row=2, column=1, padx=5)

tk.Label(product_frame, text="Price:", bg="white", font=("Arial", 12)).grid(row=3, column=0, padx=5, pady=5)
entry_price = tk.Entry(product_frame, width=30, font=("Arial", 11))
entry_price.grid(row=3, column=1, padx=5)

tk.Button(product_frame, text="Add Product", command=add_to_bill, bg="green", fg="white", font=("Arial", 11, "bold")).grid(row=4, column=0, columnspan=2, pady=10)

#------------Billing Area-----------------------------------------------------------
billing_frame = tk.Frame(root, bg="white")
billing_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(5, 1))

tk.Label(billing_frame, text="Billing Area!", font=("Arial", 12, "bold"), bg="white").pack(anchor="w")

tree_frame = tk.Frame(billing_frame)
tree_frame.pack(fill=tk.BOTH, expand=True)

scroll_y = tk.Scrollbar(tree_frame, orient="vertical")  #this is for scroll down biling area when items increases
bill_table = ttk.Treeview(tree_frame, columns=("Product", "Quantity", "Price", "Total"), show="headings", yscrollcommand=scroll_y.set)
scroll_y.config(command=bill_table.yview)
scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
bill_table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

style = ttk.Style()
style.configure("Treeview.Heading", font=("Arial", 12, "bold"))
style.configure("Treeview", font=("Arial", 11))

for col in ("Product", "Quantity", "Price", "Total"):
    bill_table.heading(col, text=col)
    bill_table.column(col, anchor="center", width=140)

#Bottom Frame
bottom_frame = tk.Frame(root, bg="white")
bottom_frame.pack(fill=tk.X, padx=10, pady=8)

total_label = tk.Label(bottom_frame, text="Total: ₹ 0.00", font=("Arial", 14, "bold"), bg="white")
total_label.pack(side=tk.LEFT)

tk.Button(bottom_frame, text="Save Bill", bg="blue", fg="white", font=("Arial", 11, "bold"), command=save_bill).pack(side=tk.RIGHT, padx=5)
tk.Button(bottom_frame, text="Print Bill", bg="gray", fg="white", font=("Arial", 11, "bold"), command=print_bill).pack(side=tk.RIGHT, padx=5)
tk.Button(bottom_frame, text="Share on WhatsApp", bg="green", fg="white", font=("Arial", 11, "bold"), command=share_whatsapp).pack(side=tk.RIGHT, padx=5)

root.mainloop()
