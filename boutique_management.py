import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import IntegrityError, Error
from datetime import date

# --------------------- Pastel Theme ---------------------
BG_COLOR = "#fce4ec"       # soft pastel pink
FRAME_COLOR = "#f8bbd0"    # darker pastel pink
TITLE_COLOR = "#6a1b9a"    # purple for headings
TEXT_COLOR = "#4a148c"     # dark violet for contrast

# --------------------- MySQL Setup ---------------------
DB_NAME = 'boutique_new_db'
DB_USER = 'root'
DB_PASSWORD = 'Dhivya@123'
DB_HOST = 'localhost'

cnx = mysql.connector.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST)
cursor = cnx.cursor()
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
cursor.execute(f"USE {DB_NAME}")

# --------------------- Tables ---------------------
tables = {
    "customer": """
        CREATE TABLE IF NOT EXISTS customer (
            customer_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            phone VARCHAR(20),
            email VARCHAR(100),
            address VARCHAR(255)
        ) ENGINE=InnoDB""",
    "product": """
        CREATE TABLE IF NOT EXISTS product (
            product_id INT AUTO_INCREMENT PRIMARY KEY,
            product_name VARCHAR(100),
            category VARCHAR(50),
            size VARCHAR(20),
            price DECIMAL(10,2),
            stock_quantity INT
        ) ENGINE=InnoDB""",
    "staff": """
        CREATE TABLE IF NOT EXISTS staff (
            staff_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            roll VARCHAR(50),
            phone_number VARCHAR(20),
            salary DECIMAL(10,2)
        ) ENGINE=InnoDB""",
    "orders": """
        CREATE TABLE IF NOT EXISTS orders (
            order_id INT AUTO_INCREMENT PRIMARY KEY,
            customer_id INT,
            staff_id INT,
            order_date DATE,
            total_amount DECIMAL(10,2),
            FOREIGN KEY (customer_id) REFERENCES customer(customer_id),
            FOREIGN KEY (staff_id) REFERENCES staff(staff_id)
        ) ENGINE=InnoDB""",
    "order_items": """
        CREATE TABLE IF NOT EXISTS order_items (
            id INT AUTO_INCREMENT PRIMARY KEY,
            order_id INT,
            product_id INT,
            quantity INT,
            price DECIMAL(10,2),
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES product(product_id)
        ) ENGINE=InnoDB""",
    "payment": """
        CREATE TABLE IF NOT EXISTS payment (
            payment_id INT AUTO_INCREMENT PRIMARY KEY,
            order_id INT,
            amount_paid DECIMAL(10,2),
            payment_date DATE,
            payment_mode VARCHAR(50),
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        ) ENGINE=InnoDB""",
    "shipping": """
        CREATE TABLE IF NOT EXISTS shipping (
            shipment_id INT AUTO_INCREMENT PRIMARY KEY,
            order_id INT,
            delivery_date DATE,
            tracking_number VARCHAR(50),
            shipping_address VARCHAR(255),
            shipping_cost DECIMAL(10,2),
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        ) ENGINE=InnoDB"""
}

for table_sql in tables.values():
    cursor.execute(table_sql)
cnx.commit()

# --------------------- Sample Data ---------------------
def populate_sample_data():
    cursor.execute("SELECT COUNT(*) FROM customer")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO customer (name,phone,email,address) VALUES ('Alice','1234567890','alice@example.com','123 Maple St')")
        cursor.execute("INSERT INTO customer (name,phone,email,address) VALUES ('Bob','9876543210','bob@example.com','456 Oak St')")
    cursor.execute("SELECT COUNT(*) FROM product")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO product (product_name,category,size,price,stock_quantity) VALUES ('T-shirt','Clothing','M',299.99,50)")
        cursor.execute("INSERT INTO product (product_name,category,size,price,stock_quantity) VALUES ('Jeans','Clothing','L',799.50,30)")
    cursor.execute("SELECT COUNT(*) FROM staff")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO staff (name,roll,phone_number,salary) VALUES ('John Doe','Manager','1112223333',50000)")
        cursor.execute("INSERT INTO staff (name,roll,phone_number,salary) VALUES ('Jane Smith','Assistant','4445556666',35000)")
    cnx.commit()

populate_sample_data()

# --------------------- Tkinter Setup ---------------------
root = tk.Tk()
root.title("👗 Boutique Management System 👗")
root.geometry("1300x700")
root.configure(bg=BG_COLOR)

frames = {}
for name in ["login","menu","customers","products","staff","orders","payment","shipping","retrieve"]:
    f = tk.Frame(root, bg=BG_COLOR)
    frames[name] = f

def show_frame(name):
    for f in frames.values(): f.pack_forget()
    frames[name].pack(fill="both", expand=True)

# --------------------- Login ---------------------
tk.Label(frames["login"], text=" 👗 Boutique Management System 👗", 
         font=("Arial", 22, "bold"), fg=TITLE_COLOR, bg=BG_COLOR).pack(pady=20)
tk.Label(frames["login"], text="Your Style, Our Passion💃🏻", 
         font=("Arial", 14, "italic"), fg=TEXT_COLOR, bg=BG_COLOR).pack(pady=5)

login_frame = tk.Frame(frames["login"], bg=FRAME_COLOR, bd=2, relief="ridge")
login_frame.pack(pady=50)

tk.Label(login_frame, text="Username:", font=("Arial", 12, "bold"), bg=FRAME_COLOR).grid(row=0,column=0,pady=5, padx=10)
username_entry = tk.Entry(login_frame)
username_entry.grid(row=0,column=1,pady=5, padx=10)
username_entry.insert(0,"Boutique")

tk.Label(login_frame, text="Password:", font=("Arial", 12, "bold"), bg=FRAME_COLOR).grid(row=1,column=0,pady=5, padx=10)
password_entry = tk.Entry(login_frame, show="*")
password_entry.grid(row=1,column=1,pady=5, padx=10)
password_entry.insert(0,"dbms")

def login():
    if username_entry.get()=='Boutique' and password_entry.get()=='dbms':
        show_frame("menu")
    else:
        messagebox.showerror("Login Failed","Invalid credentials!")

tk.Button(login_frame, text="Login", command=login, bg=TITLE_COLOR, fg="white", font=("Arial", 12, "bold")).grid(row=2,column=0,columnspan=2,pady=10)

# --------------------- Main Menu ---------------------
PASTEL_BUTTON = "#f3c6d3"  # soft pastel peach

tk.Label(frames["menu"], text="Main Menu",
         font=("Arial",18,"bold"), bg=BG_COLOR, fg=TITLE_COLOR).pack(pady=20)

tk.Button(frames["menu"], text="Customers", width=30, font=("Arial",12,"bold"),
          bg=PASTEL_BUTTON, fg="black", command=lambda: show_frame("customers")).pack(pady=10)

tk.Button(frames["menu"], text="Products", width=30, font=("Arial",12,"bold"),
          bg=PASTEL_BUTTON, fg="black", command=lambda: show_frame("products")).pack(pady=10)

tk.Button(frames["menu"], text="Staff", width=30, font=("Arial",12,"bold"),
          bg=PASTEL_BUTTON, fg="black", command=lambda: show_frame("staff")).pack(pady=10)

tk.Button(frames["menu"], text="Orders", width=30, font=("Arial",12,"bold"),
          bg=PASTEL_BUTTON, fg="black", command=lambda:[orders_module(), show_frame("orders")]).pack(pady=10)

tk.Button(frames["menu"], text="Payments", width=30, font=("Arial",12,"bold"),
          bg=PASTEL_BUTTON, fg="black", command=lambda: show_frame("payment")).pack(pady=10)

tk.Button(frames["menu"], text="Shipping", width=30, font=("Arial",12,"bold"),
          bg=PASTEL_BUTTON, fg="black", command=lambda: show_frame("shipping")).pack(pady=10)

tk.Button(frames["menu"], text="Retrieve Info", width=30, font=("Arial",12,"bold"),
          bg=PASTEL_BUTTON, fg="black", command=lambda: retrieve_customer_info()).pack(pady=10)

tk.Button(frames["menu"], text="Exit", width=30, font=("Arial",12,"bold"),
          bg=PASTEL_BUTTON, fg="black", command=root.destroy).pack(pady=10)



#-- Helper Functions ---
def populate_tree(tree, query, params=()):
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute(query, params)
    for row in cursor.fetchall():
        tree.insert("", "end", values=row)  
# --------------------- CRUD Module (with duplicate prevention) ---------------------
def create_crud_module(frame_name, table, columns):
    f = frames[frame_name]
    for w in f.winfo_children():
        w.destroy()

    tk.Label(f, text=table.capitalize(), font=("Arial",16,"bold"),bg=BG_COLOR,fg=TITLE_COLOR).pack(pady=10)
    tree = ttk.Treeview(f, columns=columns, show="headings")
    for c in columns:
        tree.heading(c, text=c)
        tree.column(c, width=140)
    tree.pack(fill="both", expand=True)

    def refresh():
        populate_tree(tree, f"SELECT * FROM {table}")

    def add_record():
        win = tk.Toplevel(root); win.title(f"Add {table.capitalize()}")
        entries = {}
        cols = columns[1:]  # skip id
        for i, col in enumerate(cols):
            tk.Label(win, text=col).grid(row=i, column=0, sticky="w", padx=6, pady=4)
            entry = tk.Entry(win); entry.grid(row=i, column=1, padx=6, pady=4)
            entries[col] = entry

        def save():
            vals = [entries[c].get().strip() for c in cols]

            # ---------- Application-level duplicate checks ----------
            try:
                if table == "customer":
                    # columns: ("customer_id","name","phone","email","address")
                    name_val, phone_val, email_val, address_val = vals
                    if not (name_val and (phone_val or email_val)):
                        messagebox.showerror("Validation", "Customer must have a name and phone or email.")
                        return
                    cursor.execute("SELECT COUNT(*) FROM customer WHERE phone=%s OR email=%s", (phone_val, email_val))
                    if cursor.fetchone()[0] > 0:
                        messagebox.showerror("Duplicate", "Customer with this phone or email already exists.")
                        return

                if table == "product":
                    # columns: ("product_id","product_name","category","size","price","stock_quantity")
                    pname, category, size, price, stock = vals
                    if not (pname and size):
                        messagebox.showerror("Validation", "Product must have a name and size.")
                        return
                    cursor.execute("SELECT COUNT(*) FROM product WHERE product_name=%s AND size=%s", (pname, size))
                    if cursor.fetchone()[0] > 0:
                        messagebox.showerror("Duplicate", "Product with this name and size already exists.")
                        return

                if table == "staff":
                    # columns: ("staff_id","name","roll","phone_number","salary")
                    sname, sroll, sphone, ssal = vals
                    if not (sname and sphone):
                        messagebox.showerror("Validation", "Staff must have a name and phone number.")
                        return
                    cursor.execute("SELECT COUNT(*) FROM staff WHERE phone_number=%s", (sphone,))
                    if cursor.fetchone()[0] > 0:
                        messagebox.showerror("Duplicate", "Staff with this phone number already exists.")
                        return

                # ---------- Perform insert ----------
                placeholders = ",".join(["%s"]*len(vals))
                cursor.execute(f"INSERT INTO {table} ({','.join(cols)}) VALUES ({placeholders})", vals)
                cnx.commit()
                win.destroy()
                refresh()
            except IntegrityError as ie:
                messagebox.showerror("DB Error", f"Integrity error: {ie}")
            except Error as e:
                messagebox.showerror("DB Error", f"Database error: {e}")

        tk.Button(win, text="Save", command=save).grid(row=len(cols), column=0,columnspan=2, pady=8)

    def edit_record():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error","Select record"); return
        data = tree.item(selected)['values']
        win = tk.Toplevel(root); win.title(f"Edit {table.capitalize()}")
        entries = {}
        cols = columns[1:]
        for i, col in enumerate(cols):
            tk.Label(win, text=col).grid(row=i,column=0, sticky="w", padx=6, pady=4)
            entry = tk.Entry(win); entry.grid(row=i,column=1, padx=6, pady=4)
            # data's order matches columns
            entry.insert(0, data[i+1] if len(data) > i+1 and data[i+1] is not None else "")
            entries[col] = entry

        def update():
            # data[0] is id
            current_id = data[0]
            vals = [entries[c].get().strip() for c in cols]

            # Duplicate checks for edit (avoid matching self)
            try:
                if table == "customer":
                    name_val, phone_val, email_val, address_val = vals
                    cursor.execute("SELECT COUNT(*) FROM customer WHERE (phone=%s OR email=%s) AND customer_id<>%s", (phone_val, email_val, current_id))
                    if cursor.fetchone()[0] > 0:
                        messagebox.showerror("Duplicate", "Another customer with this phone/email exists.")
                        return

                if table == "product":
                    pname, category, size, price, stock = vals
                    cursor.execute("SELECT COUNT(*) FROM product WHERE product_name=%s AND size=%s AND product_id<>%s", (pname, size, current_id))
                    if cursor.fetchone()[0] > 0:
                        messagebox.showerror("Duplicate", "Another product with this name & size exists.")
                        return

                if table == "staff":
                    sname, sroll, sphone, ssal = vals
                    cursor.execute("SELECT COUNT(*) FROM staff WHERE phone_number=%s AND staff_id<>%s", (sphone, current_id))
                    if cursor.fetchone()[0] > 0:
                        messagebox.showerror("Duplicate", "Another staff with this phone exists.")
                        return

                set_clause = ",".join([f"{c}=%s" for c in cols])
                cursor.execute(f"UPDATE {table} SET {set_clause} WHERE {columns[0]}=%s", vals + [current_id])
                cnx.commit(); win.destroy(); refresh()
            except IntegrityError as ie:
                messagebox.showerror("DB Error", f"Integrity error: {ie}")
            except Error as e:
                messagebox.showerror("DB Error", f"Database error: {e}")

        tk.Button(win,text="Update", command=update).grid(row=len(cols), column=0,columnspan=2, pady=8)

    def delete_record():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error","Select record"); return
        data = tree.item(selected)['values']
        if messagebox.askyesno("Confirm","Delete this record?"):
            try:
                cursor.execute(f"DELETE FROM {table} WHERE {columns[0]}=%s",(data[0],))
                cnx.commit()
                refresh()
            except Error as e:
                messagebox.showerror("DB Error", f"Database error: {e}")
    btn_frame = tk.Frame(f, bg="#ffe4ec")   # pastel pink background
    btn_frame.pack(pady=6)

    tk.Button(btn_frame, text="Add", command=add_record,
          bg="#c8f7c5", fg="black", font=("Arial", 11, "bold"),
          activebackground="#a3f0a0").grid(row=0, column=0, padx=6)

    tk.Button(btn_frame, text="Edit", command=edit_record,
          bg="#f7c5c0", fg="black", font=("Arial", 11, "bold"),
          activebackground="#ffe680").grid(row=0, column=1, padx=6)

    tk.Button(btn_frame, text="Delete", command=delete_record,
          bg="#e57373", fg="black", font=("Arial", 11, "bold"),
          activebackground="#f28b82").grid(row=0, column=2, padx=6)

    tk.Button(btn_frame, text="Refresh", command=refresh,
          bg="#e1b7e7", fg="black", font=("Arial", 11, "bold"),
          activebackground="#d8aee0").grid(row=0, column=3, padx=6)

    tk.Button(btn_frame, text="Back", command=lambda: show_frame("menu"),
          bg="#c5e7f7", fg="black", font=("Arial", 11, "bold"),
          activebackground="#9cd6f4").grid(row=0, column=4, padx=6)

    refresh()




# --------------------- CRUD modules ---------------------
create_crud_module("customers","customer",("customer_id","name","phone","email","address"))
create_crud_module("products","product",("product_id","product_name","category","size","price","stock_quantity"))
create_crud_module("staff","staff",("staff_id","name","roll","phone_number","salary"))
create_crud_module("payment","payment",("payment_id","order_id","amount_paid","payment_date","payment_mode"))
create_crud_module("shipping","shipping",("shipment_id","order_id","delivery_date","tracking_number","shipping_address","shipping_cost"))

# --------------------- Orders Module ---------------------
def orders_module():
    f = frames["orders"]
    for w in f.winfo_children():
        w.destroy()
    tk.Label(f, text="Orders", font=("Arial",16,"bold"), bg=BG_COLOR, fg=TITLE_COLOR).pack(pady=10)    

    tree = ttk.Treeview(f,columns=("order_id","customer_name","staff_name","order_date","total_amount"), show="headings")
    for c in ("order_id","customer_name","staff_name","order_date","total_amount"):
        tree.heading(c,text=c)
        tree.column(c, width=160)
    tree.pack(fill="both", expand=True)

    # Refresh function
    def refresh_orders():
        for i in tree.get_children(): tree.delete(i)
        cursor.execute("""
            SELECT o.order_id, c.name, s.name, o.order_date, o.total_amount
            FROM orders o
            LEFT JOIN customer c ON o.customer_id = c.customer_id
            LEFT JOIN staff s ON o.staff_id = s.staff_id
            ORDER BY o.order_date DESC
        """)
        for row in cursor.fetchall():
            tree.insert("", tk.END, values=row)

    # Add order function
    def add_order():
        win = tk.Toplevel(root); win.title("Add Order"); win.geometry("700x600")

        # Customer dropdown
        tk.Label(win, text="Customer:").grid(row=0,column=0, sticky="w", padx=6, pady=6)
        cursor.execute("SELECT customer_id, name FROM customer")
        customers = cursor.fetchall()
        cust_map = {f"{r[0]} - {r[1]}": r[0] for r in customers}
        cust_var = tk.StringVar()
        cust_cb = ttk.Combobox(win, values=list(cust_map.keys()), textvariable=cust_var, state="readonly")
        cust_cb.grid(row=0,column=1, sticky="w", padx=6, pady=6)

        # Staff dropdown
        tk.Label(win, text="Assign Staff:").grid(row=1,column=0, sticky="w", padx=6, pady=6)
        cursor.execute("SELECT staff_id, name FROM staff")
        staff_rows = cursor.fetchall()
        staff_map = {f"{r[0]} - {r[1]}": r[0] for r in staff_rows}
        staff_var = tk.StringVar()
        staff_cb = ttk.Combobox(win, values=list(staff_map.keys()), textvariable=staff_var, state="readonly")
        staff_cb.grid(row=1,column=1, sticky="w", padx=6, pady=6)

        # Products area
        tk.Label(win, text="Products (enter qty):").grid(row=2, column=0, sticky="w", padx=6, pady=6)
        products_frame = tk.Frame(win, bd=1, relief="sunken")
        products_frame.grid(row=3, column=0, columnspan=3, padx=6, pady=6, sticky="nsew")
        win.grid_rowconfigure(3, weight=1)
        win.grid_columnconfigure(2, weight=1)

        cursor.execute("SELECT product_id, product_name, price, stock_quantity FROM product")
        prod_rows = cursor.fetchall()
        prod_vars = []
        r = 0
        for pr in prod_rows:
            pid, pname, pprice, pstock = pr
            var = tk.IntVar()
            chk = tk.Checkbutton(products_frame, text=f"{pname} (Stock:{pstock}) - Rs {pprice}", variable=var)
            chk.grid(row=r, column=0, sticky="w", padx=4, pady=2)
            qty_entry = tk.Entry(products_frame, width=6)
            qty_entry.grid(row=r, column=1, padx=4, pady=2)
            qty_entry.insert(0,"0")
            prod_vars.append((pid, float(pprice), int(pstock), var, qty_entry, pname))
            r += 1

        # Discount + Payment
        tk.Label(win, text="Discount Type:").grid(row=4, column=0, sticky="w", padx=6, pady=6)
        discount_type = tk.StringVar(value="None")
        discount_cb = ttk.Combobox(win, values=["None","Percentage","Flat"], textvariable=discount_type, state="readonly")
        discount_cb.grid(row=4,column=1, sticky="w", padx=6, pady=6)

        tk.Label(win, text="Discount Value:").grid(row=5, column=0, sticky="w", padx=6, pady=6)
        discount_val_entry = tk.Entry(win)
        discount_val_entry.grid(row=5, column=1, sticky="w", padx=6, pady=6)
        discount_val_entry.insert(0,"0")

        tk.Label(win, text="Payment Mode:").grid(row=6, column=0, sticky="w", padx=6, pady=6)
        pay_mode = tk.StringVar(value="Cash")
        pay_cb = ttk.Combobox(win, values=["Cash","Card","UPI","NetBanking"], textvariable=pay_mode, state="readonly")
        pay_cb.grid(row=6,column=1, sticky="w", padx=6, pady=6)

        # Amount Paid (Autofill)
        amount_paid_var = tk.DoubleVar(value=0)
        tk.Label(win, text="Amount Paid:").grid(row=7, column=0, sticky="w", padx=6, pady=6)
        amount_paid_entry = tk.Entry(win, textvariable=amount_paid_var, state="readonly")
        amount_paid_entry.grid(row=7, column=1, sticky="w", padx=6, pady=6)

        # Update Amount Paid dynamically
        def update_amount_paid():
            total = sum(int(qty_entry.get() or 0) * price for pid, price, stock, var, qty_entry, pname in prod_vars if var.get())
            try:
                dval = float(discount_val_entry.get())
            except:
                dval = 0
            if discount_type.get() == "Percentage":
                discount = total * (dval/100)
            elif discount_type.get() == "Flat":
                discount = dval
            else:
                discount = 0
            final_total = max(total - discount, 0)
            amount_paid_var.set(final_total)

        # Bind changes to recalc amount
        for _, _, _, var, qty_entry, _ in prod_vars:
            var.trace_add("write", lambda *args: update_amount_paid())
            qty_entry.bind("<KeyRelease>", lambda e: update_amount_paid())
        discount_val_entry.bind("<KeyRelease>", lambda e: update_amount_paid())
        discount_cb.bind("<<ComboboxSelected>>", lambda e: update_amount_paid())

        # Save order function
        def save_order():
            if not cust_var.get():
                messagebox.showerror("Validation","Select customer"); return
            if not staff_var.get():
                messagebox.showerror("Validation","Assign staff"); return
            cust_id = cust_map[cust_var.get()]
            staff_id = staff_map[staff_var.get()]

            items = []
            total = 0.0
            for pid, price, stock, var, qty_entry, pname in prod_vars:
                if var.get():
                    try:
                        qty = int(qty_entry.get())
                    except:
                        messagebox.showerror("Validation", f"Invalid qty for {pname}"); return
                    if qty <= 0:
                        messagebox.showerror("Validation", f"Quantity must be > 0 for {pname}"); return
                    if qty > stock:
                        messagebox.showerror("Validation", f"Not enough stock for {pname} (available {stock})"); return
                    items.append((pid, qty, price))
                    total += qty * price

            if not items:
                messagebox.showerror("Validation","Select at least one product"); return

            # Discount
            try:
                dval = float(discount_val_entry.get())
            except:
                dval = 0
            if discount_type.get() == "Percentage" and dval > 0:
                discount = total * (dval/100)
            elif discount_type.get() == "Flat" and dval > 0:
                discount = dval
            else:
                discount = 0
            final_total = max(total - discount, 0)

            # Insert order
            try:
                cursor.execute("INSERT INTO orders (customer_id, staff_id, order_date, total_amount) VALUES (%s,%s,%s,%s)",
                               (cust_id, staff_id, date.today(), final_total))
                cnx.commit()
                order_id = cursor.lastrowid

                for pid, qty, price in items:
                    cursor.execute("INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (%s,%s,%s,%s)",
                                   (order_id, pid, qty, price))
                    cursor.execute("UPDATE product SET stock_quantity = stock_quantity - %s WHERE product_id = %s", (qty, pid))

                # Auto Payment
                cursor.execute("INSERT INTO payment (order_id, amount_paid, payment_date, payment_mode) VALUES (%s,%s,%s,%s)",
                               (order_id, final_total, date.today(), pay_mode.get()))

                cnx.commit()
                messagebox.showinfo("Order Saved", f"Order {order_id} saved successfully\nOriginal: Rs {total:.2f}\nDiscount: Rs {discount:.2f}\nFinal: Rs {final_total:.2f}")
                win.destroy()
                refresh_orders()
            except Error as e:
                messagebox.showerror("DB Error", f"Failed to save order: {e}")
        tk.Button(win,text="Save Order",command=save_order,bg="#a8e6cf",fg="black",font=("Arial", 12, "bold"),activebackground="#81d4b4",
                  activeforeground="black").grid(row=8, column=0, columnspan=2, pady=10)
        


    # Delete order function
    def delete_order():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error","Select order to delete"); return
        order_id = tree.item(selected)['values'][0]
        if messagebox.askyesno("Confirm","Delete this order?"):
            try:
                # Restore stock
                cursor.execute("SELECT product_id, quantity FROM order_items WHERE order_id=%s", (order_id,))
                for pid, qty in cursor.fetchall():
                    cursor.execute("UPDATE product SET stock_quantity = stock_quantity + %s WHERE product_id=%s", (qty, pid))
                # Delete related records
                cursor.execute("DELETE FROM order_items WHERE order_id=%s", (order_id,))
                cursor.execute("DELETE FROM payment WHERE order_id=%s", (order_id,))
                cursor.execute("DELETE FROM orders WHERE order_id=%s", (order_id,))
                cnx.commit()
                refresh_orders()
                messagebox.showinfo("Success", f"Order {order_id} deleted successfully")
            except Error as e:
                messagebox.showerror("DB Error", f"Failed to delete order: {e}")

    # Buttons
    btn_frame = tk.Frame(f, bg="#ffe4ec")   # pastel pink background
    btn_frame.pack(pady=6)

    tk.Button(btn_frame, text="Add Order", command=add_order,
          bg="#c8f7c5", fg="black", font=("Arial", 11, "bold"),
          activebackground="#a3f0a0", activeforeground="black",
          width=12, height=2).grid(row=0, column=0, padx=6)

    tk.Button(btn_frame, text="Delete Order", command=delete_order,
          bg="#e57373", fg="black", font=("Arial", 11, "bold"),
          activebackground="#f28b82", activeforeground="black",
          width=12, height=2).grid(row=0, column=1, padx=6)

    tk.Button(btn_frame, text="Refresh", command=refresh_orders,
          bg="#e1b7e7", fg="black", font=("Arial", 11, "bold"),
          activebackground="#d8aee0", activeforeground="black",
          width=12, height=2).grid(row=0, column=2, padx=6)

    tk.Button(btn_frame, text="Back", command=lambda: show_frame("menu"),
          bg="#c5e7f7", fg="black", font=("Arial", 11, "bold"),
          activebackground="#9cd6f4", activeforeground="black",
          width=12, height=2).grid(row=0, column=3, padx=6)


    refresh_orders()
    

# --------------------- Retrieve Customer Info (fixed, single window) ---------
def retrieve_customer_info():
    if hasattr(root, 'retrieve_window') and root.retrieve_window is not None:
        root.retrieve_window.lift()
        return

    f = tk.Toplevel(root, bg=BG_COLOR)
    f.title("Retrieve Info")
    root.retrieve_window = f

    tk.Label(f, text="Retrieve Info", font=("Arial",16,"bold"), bg=BG_COLOR, fg=TITLE_COLOR).pack(pady=10)

    # --- Dropdowns ---
    search_frame = tk.Frame(f, bg=BG_COLOR)
    search_frame.pack(pady=10)

    tk.Label(search_frame, text="Customer:", font=("Arial",11,"bold"), bg=BG_COLOR).grid(row=0,column=0, padx=5)
    cust_var = tk.StringVar()
    cursor.execute("SELECT customer_id, name FROM customer")
    cust_map = {name: cid for cid,name in cursor.fetchall()}
    ttk.Combobox(search_frame, textvariable=cust_var, values=list(cust_map.keys()), width=18).grid(row=0, column=1, padx=5)

    tk.Label(search_frame, text="Product:", font=("Arial",11,"bold"), bg=BG_COLOR).grid(row=0,column=2, padx=5)
    prod_var = tk.StringVar()
    cursor.execute("SELECT product_id, product_name FROM product")
    prod_map = {name: pid for pid,name in cursor.fetchall()}
    ttk.Combobox(search_frame, textvariable=prod_var, values=list(prod_map.keys()), width=18).grid(row=0, column=3, padx=5)

    # --- Treeview ---
    cols = ("OrderID","Customer","Product","Quantity","Total")
    tree = ttk.Treeview(f, columns=cols, show="headings", style="Treeview")
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=140)
    tree.pack(fill="both", expand=True, pady=10)

    # --- Populate Function ---
    def populate_data(cust_id=None, prod_id=None):
        query = """
            SELECT o.order_id, c.name, p.product_name, oi.quantity, o.total_amount
            FROM orders o
            JOIN customer c ON o.customer_id=c.customer_id
            JOIN order_items oi ON o.order_id=oi.order_id
            JOIN product p ON oi.product_id=p.product_id
            WHERE (%s IS NULL OR o.customer_id=%s)
              AND (%s IS NULL OR p.product_id=%s)
        """
        params = (cust_id, cust_id, prod_id, prod_id)
        populate_tree(tree, query, params)

    # --- Buttons ---
    tk.Button(search_frame, text="Search",
              command=lambda: populate_data(cust_map.get(cust_var.get()), prod_map.get(prod_var.get())),
              bg="#64b5f6", fg="white", font=("Arial",11,"bold"), width=12).grid(row=0, column=4, padx=5)

    tk.Button(search_frame, text="Reset",
              command=lambda: populate_data(),
              bg="#81c784", fg="white", font=("Arial",11,"bold"), width=12).grid(row=0, column=5, padx=5)

    populate_data()  # initial load

    tk.Button(f, text="Close",
              command=lambda: (f.destroy(), setattr(root, 'retrieve_window', None)),
              bg="#e57373", fg="white", font=("Arial",11,"bold"), width=12).pack(pady=10)


# --------------------- Start App ---------------------
show_frame("login")
root.mainloop()

try:
    cursor.close()
    cnx.close()
except:
    pass
