import requests 
from ..models import Producto

API_URL = 'https://fakestoreapi.com/products'
def get_products() -> list[Producto]:
    response = requests.get(API_URL)
    if response.status_code != 200:
        print(f"Error al obtener productos: {response.status_code}")
        return []
    return response.json()

def load_products():
    if Producto.objects.count():
        return "Productos ya cargados"
    products = get_products()
    for product in products:
        del product["category"]
        del product["rating"]
        Producto.objects.create(**product)
    return f"{len(products)} productos cargados"