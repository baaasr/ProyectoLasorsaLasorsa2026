import requests
from typing import List, Dict, Optional, Tuple
from frontend.config import API_BASE_URL as url

API_SALES_URL = url+"sales"

class SaleService:
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            res = requests.get(f"{API_SALES_URL}/", timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, res.json().get("detail", "Error cargando ventas")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"

    @staticmethod
    def create_sale(
        cod_lote: str,
        fecha_venta: str,
        cod_vendedor: int,
        cod_comprador: int,
        forma_pago: str
    ) -> Tuple[bool, Optional[str]]:
        try:
            payload = {
                "CodLote": cod_lote,
                "FechaVenta": fecha_venta,
                "CodVendedor": cod_vendedor,
                "CodComprador": cod_comprador,
                "FormaPago": forma_pago
            }

            res = requests.post(
                f"{API_SALES_URL}/",
                json=payload,
                timeout=5
            )

            if res.status_code == 201:
                return True, None

            return False, res.text

        except requests.exceptions.RequestException as e:
            return False, f"Error de red: {e}"