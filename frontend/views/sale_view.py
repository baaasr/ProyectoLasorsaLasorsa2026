import customtkinter as ctk
from tkinter import messagebox
from frontend.services.sale_service import SaleService
from frontend.services.customer_service import CustomerService
from frontend.services.product_service import ProductService
from frontend.config import COLORS

class SaleView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)

        self.cart_items = []
        self.customers_data = {}
        self.products_data = {}

        # Columna Izquierda: Generar Venta
        self.checkout_frame = ctk.CTkFrame(self, corner_radius=10)
        self.checkout_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(self.checkout_frame, text="Nueva Venta", font=ctk.CTkFont(size=18, weight="bold")).pack(padx=20, pady=(20, 15))
        text_var = ctk.StringVar()
        text_var.trace_add("write", self.load_dropdowns)

        #Barra de busqueda de clientes
        self.cb_customers = ctk.CTkEntry(self.checkout_frame, textvariable=text_var,placeholder_text="Cliente")
        self.cb_customers.pack(padx=20, pady=8, fill="x")

        self.sf_customers = ctk.CTkScrollableFrame(self.checkout_frame, label_text="")
        self.sf_customers.pack(fill="both", expand=True, padx=16, pady=(0, 8))
        self.sf_customers.pack_forget()

        self.cb_customers.bind("<Enter>", self.load_customers())
        self.cb_customers.bind("<Leave>", self.hide_scrollable_frame(self.sf_customers))

        #Barra de busqueda de productos
        text_var_2 = ctk.StringVar()
        text_var_2.trace_add("write", self.load_dropdowns)
        
        self.cb_products = ctk.CTkEntry(self.checkout_frame, textvariable=text_var_2,placeholder_text="Producto")
        self.cb_products.pack(padx=20, pady=8, fill="x")
        
        self.sf_products = ctk.CTkScrollableFrame(self.checkout_frame, label_text="")
        self.sf_products.pack(fill="both", expand=True, padx=16, pady=(0, 8))
        self.sf_products.pack_forget()

        self.cb_products.bind("<Enter>", self.load_products())
        self.cb_products.bind("<Leave>", self.hide_scrollable_frame(self.sf_products))

        self.txt_qty = ctk.CTkEntry(self.checkout_frame, placeholder_text="Cantidad")
        self.txt_qty.pack(padx=20, pady=8, fill="x")

        btn_add = ctk.CTkButton(self.checkout_frame, text="Agregar al Carrito", command=self.add_to_cart, fg_color=COLORS["info"])
        btn_add.pack(padx=20, pady=8, fill="x")

        self.cart_box = ctk.CTkTextbox(self.checkout_frame, height=120)
        self.cart_box.pack(padx=20, pady=8, fill="x")

        self.lbl_total = ctk.CTkLabel(self.checkout_frame, text="Total: $0.00", font=ctk.CTkFont(size=16, weight="bold"))
        self.lbl_total.pack(padx=20, pady=8)

        btn_process = ctk.CTkButton(self.checkout_frame, text="Confirmar Venta", command=self.process_sale, fg_color=COLORS["success"])
        btn_process.pack(padx=20, pady=(5, 15), fill="x")

        # Columna Derecha: Historial y Detalles
        self.history_frame = ctk.CTkFrame(self, corner_radius=10)
        self.history_frame.grid(row=0, column=1, padx=(0, 15), pady=15, sticky="nsew")

        ctk.CTkLabel(self.history_frame, text="Registro de Ventas", font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=15, pady=15)
        self.scroll = ctk.CTkScrollableFrame(self.history_frame)
        self.scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        #self.load_dropdowns()
        self.load_sales_history()

    def load_dropdowns(self,*args):
       self.load_customers()
       self.load_products()

    def load_customers(self):
        customers, err = CustomerService.get_all()
         
        name = self.cb_customers.get().strip().lower()

        if not self.checkout_frame.focus_get() == self.cb_customers._entry:
            filters = customers
            #self.sf_customers.pack_forget()
            #print(filters)
        else:
            
            filters = [ c for c in customers if name in c["name"].lower()]
            #print(filters)
        self.customers_data = {f"#{c['id']} - {c['name']}": c["id"] for c in filters}

        for widget in self.sf_customers.winfo_children():
                    widget.destroy()

        self.sf_customers.pack(fill="both", expand=True, padx=16, pady=(0, 8))
        
        if not filters:
            ctk.CTkLabel(self.sf_customers, text="Sin resultados").pack(pady=10)
            return
        
        for item in self.customers_data:
            c_button=ctk.CTkButton(self.sf_customers, text=item)
            c_button.configure(command=lambda b=c_button: self.load_option(self.cb_customers,b,self.sf_customers))
            c_button.pack( anchor="w", padx=8, pady=2)

    def load_products(self):
        #2. Cargar Productos
        prods, err = ProductService.get_all()
        name = self.cb_products.get().strip().lower()
        filters = prods

        if not self.checkout_frame.focus_get() == self.cb_products._entry:
            filters = prods
            #self.sf_products.pack_forget()
            #print(filters)
        else:
        
            filters = [ c for c in prods if name in c["name"].lower()]
            #print(filters)
        self.products_data = {
                    f"#{p['id']} {p['name']} (${p['price']})": {
                        "id": p["id"], 
                        "price": p["price"], 
                        "name": p["name"]
                    } for p in filters
                }

        for widget in self.sf_products.winfo_children():
                    widget.destroy()

        self.sf_products.pack(fill="both", expand=True, padx=16, pady=(0, 8))
        
        if not filters:
            ctk.CTkLabel(self.sf_products, text="Sin resultados").pack(pady=10)
            return
        
        for item in self.products_data:
            p_button=ctk.CTkButton(self.sf_products, text=item)
            p_button.configure(command=lambda c=p_button: self.load_option(self.cb_products,c,self.sf_products))
            p_button.pack(anchor="w", padx=8, pady=2)

    def load_option(self,entry:ctk.CTkEntry,buttom:ctk.CTkButton,sf:ctk.CTkScrollableFrame):
         entry.set(buttom.cget("text"))
         sf.pack_forget()
    
    def show_scrollable_frame(self,sf:ctk.CTkScrollableFrame):
        sf.pack(fill="both", expand=True, padx=16, pady=(0, 8))

    def hide_scrollable_frame(self,sf:ctk.CTkScrollableFrame):
        sf.pack(fill="both", expand=True, padx=16, pady=(0, 8))
    
    def add_to_cart(self):
        selected_prod = self.cb_products.get()
        qty_str = self.txt_qty.get().strip()
        print(selected_prod)
        print(qty_str)
        print(self.products_data)

        if selected_prod not in self.products_data or not qty_str.isdigit():
            messagebox.showwarning("Atención", "Seleccioná un producto y una cantidad válida")
            return

        qty = int(qty_str)
        if qty <= 0:
            return

        prod_info = self.products_data[selected_prod]
        subtotal = prod_info["price"] * qty
        self.cart_items.append({"product_id": prod_info["id"], "name": prod_info["name"], "quantity": qty, "price": prod_info["price"], "subtotal": subtotal})

        self.update_cart_display()
        self.txt_qty.delete(0, "end")

    def update_cart_display(self):
        self.cart_box.delete("1.0", "end")
        total = 0.0
        for item in self.cart_items:
            self.cart_box.insert("end", f"{item['name']} x{item['quantity']} = ${item['subtotal']:.2f}\n")
            total += item["subtotal"]
        self.lbl_total.configure(text=f"Total: ${total:.2f}")

    def process_sale(self):
        selected_cust = self.cb_customers.get()
        if selected_cust not in self.customers_data or not self.cart_items:
            messagebox.showwarning("Atención", "Debe seleccionar un cliente y tener productos en el carrito")
            return

        customer_id = self.customers_data[selected_cust]
        items_payload = [{"product_id": i["product_id"], "quantity": i["quantity"]} for i in self.cart_items]

        ok, err = SaleService.create_sale(customer_id, items_payload)
        if not ok:
            messagebox.showerror("Error", err)
            return

        messagebox.showinfo("Éxito", "Venta procesada con éxito")
        self.cart_items.clear()
        self.update_cart_display()
        self.load_dropdowns()
        self.load_sales_history()

    def load_sales_history(self):
        for w in self.scroll.winfo_children():
            w.destroy()

        sales, _ = SaleService.get_all()
        if not sales:
            return

        for s in sales:
            card = ctk.CTkFrame(self.scroll, corner_radius=8, fg_color=COLORS["bg_card"])
            card.pack(fill="x", padx=5, pady=5)

            ctk.CTkLabel(card, text=f"Venta #{s['id']} | Cliente: {s['customer_name']} | Fecha: {s['date']} | Total: ${s['total']:.2f}", font=ctk.CTkFont(size=13, weight="bold")).pack(anchor="w", padx=10, pady=(8, 4))

            details_text = " | ".join([f"{item['product_name']} (x{item['quantity']} a ${item['unit_price']:.2f})" for item in s["items"]])
            ctk.CTkLabel(card, text=f"Detalle: {details_text}", text_color=COLORS["muted_text"], font=ctk.CTkFont(size=12)).pack(anchor="w", padx=10, pady=(0, 8))

    def refresh(self):
        """Actualiza todos los datos de la vista al enfocarla."""
        self.load_dropdowns()
        self.load_sales_history()