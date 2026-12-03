import customtkinter as ctk
from typing import Callable, Dict
from frontend.config import COLORS

class ProductCard(ctk.CTkFrame):
    def __init__(
        self,
        master,
        product: Dict,
      on_edit: Callable[[Dict], None],
      on_delete: Callable[[str], None]
    ):
        super().__init__(master, corner_radius=8, fg_color=COLORS["bg_card"])
        self.product = product

        info_text = ( f"{product['CodLote']}  |  "f"Zona: {product['Zona']}  |  " f"Superficie: {product['Superficie']} m²  |  "f"Disponible: {product['Disponible']}  |  "f"Precio por m²: ${product['Precio_m2']}")
        self.label = ctk.CTkLabel(self, text=info_text, anchor="w", font=ctk.CTkFont(size=14))
        self.label.pack(side="left", padx=15, pady=10, fill="x", expand=True)

        self.btn_delete = ctk.CTkButton(
            self,
            text="Eliminar",
            width=70,
            fg_color=COLORS["danger"],
            hover_color=COLORS["danger_hover"],
            command=lambda: on_delete(product["CodLote"])
        )
        self.btn_delete.pack(side="right", padx=(5, 10), pady=8)

        self.btn_edit = ctk.CTkButton(
            self,
            text="Editar",
            width=70,
            fg_color=COLORS["info"],
            hover_color=COLORS["info_hover"],
            command=lambda: on_edit(product)
        )
        self.btn_edit.pack(side="right", padx=5, pady=8)