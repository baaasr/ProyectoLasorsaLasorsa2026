import requests
from typing import List, Dict, Optional, Tuple
from frontend.config import API_BASE_URL as url

API_PRODUCTS_URL = url+"products"

class ProductService:
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            res = requests.get(f"{API_PRODUCTS_URL}/", timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, f"Error {res.status_code}: No se pudo obtener la lista"
        except requests.exceptions.RequestException as e:
            return None, f"Sin conexión con el servidor: {e}"

    @staticmethod
    def create(cod: str, zona: str, superficie: int, disponible: str, precio: int):
        payload = {
            "CodLote": cod,
            "Zona": zona,
            "Superficie": superficie,
            "Disponible": disponible,
            "Precio_m2": precio
        }
        try:
            res = requests.post(f"{API_PRODUCTS_URL}/", json=payload, timeout=5)
            if res.status_code == 201:
                return res.json(), None
            return None, f"Error {res.status_code}: {res.text}"
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"

    @staticmethod
    def update(product_id: str, zona: str, superficie: int, disponible: str, precio: int):
        payload = {
            "Zona": zona,
            "Superficie": superficie,
            "Disponible": disponible,
            "Precio_m2": precio
        }
        try:
            res = requests.put(f"{API_PRODUCTS_URL}/{product_id}", json=payload, timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, f"Error {res.status_code}: {res.text}"
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"

    @staticmethod
    def delete(product_id: str) -> Tuple[bool, Optional[str]]:
        try:
            res = requests.delete(f"{API_PRODUCTS_URL}/{product_id}", timeout=5)
            if res.status_code == 200:
                return True, None
            return False, f"Error {res.status_code}: No se pudo eliminar"
        except requests.exceptions.RequestException as e:
            return False, f"Error de red: {e}"