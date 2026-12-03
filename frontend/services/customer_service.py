import requests
from typing import List, Dict, Optional, Tuple
from frontend.config import API_BASE_URL as url

API_CUSTOMERS_URL = url+"customers"

class CustomerService:
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            res = requests.get(f"{API_CUSTOMERS_URL}/", timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, res.json().get("detail", "Error cargando clientes")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"

    @staticmethod
    def get_all_by_name(customer_name:str) -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            res = requests.get(f"{API_CUSTOMERS_URL}/{customer_name}",timeout=5)
            if res.status_code == 200:
                print(res)
                print("Resultados encontrados")
                return res.json(), None
            return None, res.json().get("detail", "Error cargando clientes")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"
    @staticmethod
    def create(
        nombre: str,
        documento: str,
        domicilio: str,
        telefono: str,
        mail: str
    ) -> Tuple[Optional[Dict], Optional[str]]:
        try:
            res = requests.post(
                f"{API_CUSTOMERS_URL}/",
                json={
                    "ApellidoyNombre": nombre,
                    "Documento": documento,
                    "Domicilio": domicilio,
                    "Telefono": telefono,
                    "Mail": mail
                },
                timeout=5
            )
            if res.status_code == 201:
                return res.json(), None
            return None, res.json().get("detail", "Error creando cliente")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"
        
    @staticmethod
    def delete(customer_id: int) -> Tuple[bool, Optional[str]]:
        try:
            res = requests.delete(f"{API_CUSTOMERS_URL}/{customer_id}", timeout=5)
            if res.status_code == 200:
                return True, None
            return False, res.json().get("detail", "No se puede eliminar")
        except requests.exceptions.RequestException as e:
            return False, f"Error de red: {e}"