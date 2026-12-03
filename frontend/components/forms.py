import customtkinter as ctk
from typing import Callable, Optional, Dict
from frontend.config import COLORS

class ProductForm(ctk.CTkFrame):
    def __init__(self, master, on_save: Callable[ [Optional[str], str, str, int, str, int], None]):
        super().__init__(master, corner_radius=10)
        self.on_save = on_save
        self.current_editing_cod: Optional[str] = None 

        self.title_lbl = ctk.CTkLabel(self, text="Datos del Lote", font=ctk.CTkFont(size=18, weight="bold"))
        self.title_lbl.pack(padx=20, pady=(20, 15))

        self.txt_cod = ctk.CTkEntry(self, placeholder_text="Código de Lote")
        self.txt_cod.pack(padx=20, pady=8, fill="x")

        self.txt_zona = ctk.CTkEntry(self, placeholder_text="Zona")
        self.txt_zona.pack(padx=20, pady=8, fill="x")

        self.txt_superficie = ctk.CTkEntry(self, placeholder_text="Superficie")
        self.txt_superficie.pack(padx=20, pady=8, fill="x")

        self.txt_disponible = ctk.CTkComboBox(
            self,
            values=["SI", "NO"],
            state="readonly"
        )
        self.txt_disponible.pack(padx=20, pady=8, fill="x")
        self.txt_disponible.set("SI")

        self.txt_precio = ctk.CTkEntry(self, placeholder_text="Precio por m²")
        self.txt_precio.pack(padx=20, pady=8, fill="x")


        self.btn_save = ctk.CTkButton(
            self,
            text="Agregar Lote",
            command=self._handle_save,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"]
        )
        self.btn_save.pack(padx=20, pady=(15, 5), fill="x")

        self.btn_cancel = ctk.CTkButton(
            self,
            text="Cancelar Edición",
            command=self.clear,
            fg_color=COLORS["cancel"],
            hover_color=COLORS["cancel_hover"]
        )

        self.status_lbl = ctk.CTkLabel(self, text="", text_color=COLORS["status_ok"])
        self.status_lbl.pack(padx=20, pady=12)

    def _handle_save(self):
        cod_raw = self.txt_cod.get().strip()
        zona_raw = self.txt_zona.get().strip()
        superficie_raw = self.txt_superficie.get().strip()
        disponible_raw = self.txt_disponible.get().strip()
        precio_raw = self.txt_precio.get().strip()

        if not cod_raw or not zona_raw or not superficie_raw  or not precio_raw:
            self.set_status("Todos los campos son obligatorios.", is_error=True)
            return

        try:
            cod = cod_raw
            zona = zona_raw
            superficie = int(superficie_raw)
            disponible = disponible_raw
            precio = int(precio_raw)
        
            if superficie <= 0 or precio <= 0:
                self.set_status(
                "La superficie y el precio deben ser mayores que cero.",
                is_error=True
                )
                return
        except ValueError:
            self.set_status(
                "La superficie y el precio deben ser números enteros.",
                is_error=True
            )
            return

        self.on_save(self.current_editing_cod, cod,zona, superficie, disponible, precio)

    def populate(self, lote: Dict):
        self.current_editing_cod = lote["CodLote"]
        self.txt_cod.configure(state="disabled")   

        self.txt_cod.delete(0, "end")
        self.txt_cod.insert(0, lote["CodLote"])

        self.txt_zona.delete(0, "end")
        self.txt_zona.insert(0, lote["Zona"])

        self.txt_superficie.delete(0, "end")
        self.txt_superficie.insert(0, str(lote["Superficie"]))

        self.txt_disponible.set(lote["Disponible"]) 

        self.txt_precio.delete(0, "end")
        self.txt_precio.insert(0, str(lote["Precio_m2"]))

        self.btn_save.configure(text="Guardar Cambios", fg_color=COLORS["success"])
        self.btn_cancel.pack(padx=20, pady=(5, 0), fill="x")
        self.set_status(f"Modificando lote {lote['CodLote']}")

    def clear(self):
        self.current_editing_cod = None
        self.txt_cod.configure(state="normal")
        self.txt_cod.delete(0, "end")
        self.txt_zona.delete(0, "end")
        self.txt_superficie.delete(0, "end")
        self.txt_disponible.set("SI")
        self.txt_precio.delete(0, "end")
        self.btn_save.configure(text="Agregar Lote", fg_color=COLORS["primary"])
        self.btn_cancel.pack_forget()

    def set_status(self, text: str, is_error: bool = False):
        self.status_lbl.configure(
            text=text,
            text_color=COLORS["status_err"] if is_error else COLORS["status_ok"]
        )