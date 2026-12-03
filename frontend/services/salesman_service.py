import requests
from typing import List, Dict, Optional, Tuple
from frontend.config import API_BASE_URL as url

API_VENDEDORES_URL = url + "vendedor"


class VendedorService:
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            res = requests.get(f"{API_VENDEDORES_URL}/", timeout=5)

            if res.status_code == 200:
                return res.json(), None

            return None, res.text

        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"