import customtkinter as ctk
from tkinter import messagebox
from frontend.services.sale_service import SaleService
from frontend.services.customer_service import CustomerService
from frontend.services.product_service import ProductService
from frontend.config import COLORS
from frontend.services.salesman_service import VendedorService
from datetime import datetime, date


class SaleView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)

        self.customers_data = {}
        self.products_data = {}

        # Columna Izquierda: Generar Venta
        self.checkout_frame = ctk.CTkFrame(self, corner_radius=10)
        self.checkout_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(self.checkout_frame, text="Nueva Venta", font=ctk.CTkFont(size=18, weight="bold")).pack(padx=20, pady=(20, 15))
        text_var = ctk.StringVar()
        text_var.trace_add("write", lambda *args: self.load_customers())

        #Barra de busqueda de clientes
        self.cb_customers = ctk.CTkEntry(self.checkout_frame, textvariable=text_var,placeholder_text="Cliente")
        self.cb_customers.pack(padx=20, pady=8, fill="x")

        self.sf_customers = ctk.CTkScrollableFrame(self.checkout_frame, label_text="", height=110)
        self.sf_customers.pack(fill="x", padx=16, pady=(0, 8))
        self.sf_customers.pack_forget()
        self.cb_customers.bind(
            "<Button-1>",
            lambda event: (
                self.load_customers(),
                self.sf_customers.pack(fill="x", padx=16, pady=(0, 8), before=self.cb_products)
            )
        )
        self.cb_customers.bind("<Leave>", lambda event: self.hide_dropdown(event, self.cb_customers, self.sf_customers))
        self.cb_customers._entry.bind("<Leave>", lambda event: self.hide_dropdown(event, self.cb_customers, self.sf_customers))
        self.sf_customers.bind("<Leave>", lambda event: self.hide_dropdown(event, self.cb_customers, self.sf_customers))
        """         self.cb_customers.bind("<Enter>", self.load_customers())
        self.cb_customers.bind("<Leave>", self.hide_scrollable_frame(self.sf_customers)) """

        #Barra de busqueda de productos
        text_var_2 = ctk.StringVar()
        text_var_2.trace_add("write", lambda *args: self.load_products())
        
        self.cb_products = ctk.CTkEntry(self.checkout_frame, textvariable=text_var_2,placeholder_text="Producto")
        self.cb_products.pack(padx=20, pady=8, fill="x")
        
        self.sf_products = ctk.CTkScrollableFrame(self.checkout_frame, label_text="", height=110)
        self.sf_products.pack(fill="x", padx=16, pady=(0, 8))
        self.sf_products.pack_forget()
        self.cb_products.bind(
            "<Button-1>",
            lambda event: (
                self.load_products(),
                self.sf_products.pack(fill="x", padx=16, pady=(0, 8), before=self.lbl_lote)
            )
        )
        self.cb_products.bind("<Leave>", lambda event: self.hide_dropdown(event, self.cb_products, self.sf_products))
        self.cb_products._entry.bind("<Leave>", lambda event: self.hide_dropdown(event, self.cb_products, self.sf_products))
        self.sf_products.bind("<Leave>", lambda event: self.hide_dropdown(event, self.cb_products, self.sf_products))
        # self.cb_products.bind("<Enter>", self.load_products())
        # self.cb_products.bind("<Leave>", self.hide_scrollable_frame(self.sf_products))

        self.lbl_lote = ctk.CTkLabel(
        self.checkout_frame,
        text="Seleccioná un lote para realizar la venta" )
        self.lbl_lote.pack(padx=20, pady=8)

        self.lbl_vendedor = ctk.CTkLabel(
        self.checkout_frame,
            text="Seleccioná un vendedor"
        )
        self.lbl_vendedor.pack(padx=20, pady=(8, 2))

        self.cb_vendedor = ctk.CTkComboBox(
            self.checkout_frame,
            values=[],
            state="readonly"
        )
        self.cb_vendedor.pack(padx=20, pady=8, fill="x")

        self.load_vendedores()

        self.txt_fecha = ctk.CTkEntry(
            self.checkout_frame,
            placeholder_text="Fecha de venta (DD/MM/AAAA)"
        )
        self.txt_fecha.pack(padx=20, pady=8, fill="x")
        self.txt_fecha.insert(0, date.today().strftime("%d/%m/%Y"))
        self.txt_fecha.configure(state="readonly")

        self.cb_forma_pago = ctk.CTkComboBox(
            self.checkout_frame,
            values=["Efectivo", "Cuotas"],
            state="readonly"
        )
        self.cb_forma_pago.pack(padx=20, pady=8, fill="x")
        self.cb_forma_pago.set("Efectivo")

        btn_process = ctk.CTkButton(self.checkout_frame, text="Confirmar Venta", command=self.process_sale, fg_color=COLORS["success"])
        btn_process.pack(padx=20, pady=(5, 15), fill="x")

        # Columna Derecha: Historial y Detalles
        self.history_frame = ctk.CTkFrame(self, corner_radius=10)
        self.history_frame.grid(row=0, column=1, padx=(0, 15), pady=15, sticky="nsew")

        ctk.CTkLabel(self.history_frame, text="Registro de Ventas", font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=15, pady=15)
        self.scroll = ctk.CTkScrollableFrame(self.history_frame)
        self.scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))



    def load_dropdowns(self,*args):
       self.load_customers()
       self.load_products()

    def load_customers(self):
        customers, err = CustomerService.get_all()

        if err:
            return

        name = self.cb_customers.get().strip().lower()

        if self.checkout_frame.focus_get() != self.cb_customers._entry:
            filters = customers
        else:
            filters = [
                c for c in customers
                if name in f"#{c['CodComprador']} - {c['ApellidoyNombre']}".lower()
            ]

        self.customers_data = {
            f"#{c['CodComprador']} - {c['ApellidoyNombre']}": c["CodComprador"]
            for c in filters
        }

        for widget in self.sf_customers.winfo_children():
            widget.destroy()

        for customer_name in self.customers_data:
            btn = ctk.CTkButton(
                self.sf_customers,
                text=customer_name,
                anchor="w",
                fg_color="transparent",
                text_color=("black", "white"),
                hover_color=COLORS["primary_hover"]
            )
            btn.configure(
                command=lambda b=btn: self.load_option(
                    self.cb_customers, b, self.sf_customers
                )
            )
            btn.pack(fill="x", padx=5, pady=2)


    def load_products(self):
        prods, err = ProductService.get_all()

        if err:
            return

        name = self.cb_products.get().strip().lower()

        if self.checkout_frame.focus_get() != self.cb_products._entry:
            filters = prods
        else:
            filters = [
                p for p in prods
                if name in f"#{p['CodLote']} - {p['Zona']} ({p['Superficie']} m²)".lower()
            ]

        self.products_data = {
            f"#{p['CodLote']} - {p['Zona']} ({p['Superficie']} m²)": p["CodLote"]
            for p in filters
            if p["Disponible"].upper() == "SI"
        }

        for widget in self.sf_products.winfo_children():
            widget.destroy()

        if not self.products_data:
            ctk.CTkLabel(
                self.sf_products,
                text="No hay lotes disponibles"
            ).pack(pady=10)
            return

        for item in self.products_data:
            p_button = ctk.CTkButton(self.sf_products, text=item)
            p_button.configure(
                command=lambda b=p_button: self.load_option(
                    self.cb_products, b, self.sf_products
                )
            )
            p_button.pack(anchor="w", padx=8, pady=2)


    def load_vendedores(self):
        vendedores, err = VendedorService.get_all()

        if err:
            messagebox.showerror("Error", f"No se pudieron cargar los vendedores: {err}")
            return

        self.vendedores_data = {
            v["ApellidoyNombre"]: v["CodVendedor"]
            for v in vendedores
        }

        self.cb_vendedor.configure(
            values=list(self.vendedores_data.keys())
        )
    def hide_dropdown(self, event, entry, sf):
        widget = self.winfo_containing(event.x_root, event.y_root)

        while widget:
            if widget == entry or widget == entry._entry or widget == sf:
                return
            widget = widget.master

        sf.pack_forget()
    def load_option(self, entry, button, sf): 
        entry.delete(0, "end")
        entry.insert(0, button.cget("text"))
        sf.pack_forget()

    def get_selected_customer_id(self):
        selected_name = self.cb_customers.get()
        return self.customers_data.get(selected_name)
    
    def get_selected_product_id(self):
        selected_product = self.cb_products.get()
        return self.products_data.get(selected_product)

    def get_selected_salesman_id(self):
        selected_salesman = self.cb_vendedor.get()
        return self.vendedores_data.get(selected_salesman)

    def process_sale(self):
        cod_comprador = self.get_selected_customer_id()
        cod_lote = self.get_selected_product_id()
        cod_vendedor = self.get_selected_salesman_id()
        fecha = self.txt_fecha.get().strip()
        forma_pago = self.cb_forma_pago.get()

        if not cod_comprador:
            messagebox.showwarning("Atención", "Seleccioná un comprador.")
            return

        if not cod_lote:
            messagebox.showwarning("Atención", "Seleccioná un lote.")
            return

        if not cod_vendedor:
            messagebox.showwarning("Atención", "Seleccioná un vendedor.")
            return

        if not fecha:
            messagebox.showwarning("Atención", "Ingresá la fecha de venta.")
            return
        try:
            datetime.strptime(fecha, "%d/%m/%Y")
        except ValueError:
            messagebox.showwarning(
                "Atención",
                "Ingresá una fecha válida con el formato DD/MM/AAAA."
            )
            return

        if forma_pago not in ["Efectivo", "Cuotas"]:
            messagebox.showwarning("Atención", "Seleccioná una forma de pago válida.")
            return

        success, err = SaleService.create_sale(
            cod_lote,
            fecha,
            cod_vendedor,
            cod_comprador,
            forma_pago
        )

        if success:
            messagebox.showinfo("Venta", "¡Venta registrada correctamente!")

            self.cb_customers.delete(0, "end")
            self.cb_products.delete(0, "end")

            self.load_dropdowns()
            self.load_sales_history()
        else:
            messagebox.showerror("Error", f"No se pudo registrar la venta:\n{err}")
    
    """     def show_scrollable_frame(self,sf:ctk.CTkScrollableFrame):
        sf.pack(fill="both", expand=True, padx=16, pady=(0, 8))
    def hide_scrollable_frame(self, sf: ctk.CTkScrollableFrame):
         sf.pack_forget() """

    """     def hide_scrollable_frame(self,sf:ctk.CTkScrollableFrame):
        sf.pack(fill="both", expand=True, padx=16, pady=(0, 8))
     """
  
    def load_sales_history(self):
        for w in self.scroll.winfo_children():
            w.destroy()

        sales, err = SaleService.get_all()

        if err:
            messagebox.showerror("Error", f"No se pudo cargar el historial: {err}")
            return

        if not sales:
            ctk.CTkLabel(
                self.scroll,
                text="Todavía no hay ventas registradas."
            ).pack(pady=10)
            return

        for s in sales:
            card = ctk.CTkFrame(
                self.scroll,
                corner_radius=8,
                fg_color=COLORS["bg_card"]
            )
            card.pack(fill="x", padx=5, pady=5)

            texto = (
                f"Venta #{s['CodVenta']} | "
                f"Lote: {s['CodLote']} | "
                f"Fecha: {s['FechaVenta']}\n"
                f"Cliente: {s['comprador']} | "
                f"Vendedor: {s['vendedor']}\n"
                f"Total: ${s['Total']:.2f} | "
                f"Forma de pago: {s['FormaPago']}"
            )

            ctk.CTkLabel(
                card,
                text=texto,
                font=ctk.CTkFont(size=13),
                justify="left"
            ).pack(anchor="w", padx=10, pady=10)

    def refresh(self):
        """Actualiza todos los datos de la vista al enfocarla."""
        self.load_dropdowns()
        self.load_vendedores()
        self.load_sales_history()