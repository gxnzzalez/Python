import requests

URL_PRODUCTOS = "https://dummyjson.com/products"
PRODUCTOS_EJEMPLO = [
    {
        "id": 1, "title": "Router", "category": "redes",
        "price": 80.0, "stock": 2, "rating": 2.5,
        "tags": ["wifi", "redes"],
        "dimensions": {"width": 20, "height": 5, "depth": 15},
        "reviews": [{"rating": 5}, {"rating": 3}, {"rating": 4}],
    },
    {
        "id": 2, "title": "Switch", "category": "redes",
        "price": 120.0, "stock": 0, "rating": 4.1,
        "tags": [], "dimensions": {}, "reviews": [],
    },
    {
        "id": 3, "title": "UPS", "category": "energia",
        "price": 100.0, "stock": 9, "rating": 4.5,
        "tags": ["rack"], "dimensions": {},
        "reviews": [{"rating": 2}, {"rating": 5}],
    },
]



def obtener_productos(limite=10):
    """Consulta DummyJSON y devuelve la lista 'products'.

    Propaga RequestException si falla HTTP o la conexión y ValueError si
    la respuesta no contiene la estructura esperada.
    """
    if not isinstance(limite, int) or isinstance(limite, bool) or limite <= 0:
        raise ValueError("El límite debe ser un entero positivo")

    respuesta = requests.get(
        URL_PRODUCTOS,
        params={"limit": limite},
        timeout=10,
    )
    respuesta.raise_for_status() #  Si servidor devuelve error lanza excepción HTTPError
    datos = respuesta.json()

    if not isinstance(datos, dict) or not isinstance(datos.get("products"), list):
        raise ValueError("Respuesta inesperada: falta la lista 'products'")

    return datos["products"]


def mostrar_productos(productos):
    lista = obtener_productos()
    print('-'*80)
    print(f"{'ID':<5}{'PRODUCTO':<30}{'CATEGORIA':<10}{'PRECIO':<10}{'STOCK':<15}")
    print('-'*80)
    for x in productos:
        print(f"{x["id"]:<5}{x["title"]:<30}{x["category"]:<10}{x["price"]:<10}{x["stock"]:<15}")

def buscar_por_titulo(productos, texto):
    texto = texto.strip().lower()
    resultados = []
    for x in productos:
        if texto in x['title'].lower():
            resultados.append(x)
    return resultados
    
    
def filtrar_productos(productos, categoria=None, precio_max=None, solo_disponibles= False):
    resultado = [] 
    for x in productos:
        if categoria != None:
            categoria = categoria.strip()
        if ( categoria == None or categoria == x['category']) and ( precio_max == None or precio_max > x['price']) and ( solo_disponibles == False or x['stock'] > 0):
            resultado.append(x)
    return resultado   

def calcular_estadisticas(productos):

    total = len(productos)
    suma = 0
    stock = 0
    precio_medio = 0
    mas_caro = None
    por_categoria = {} 

    if total != 0:
        mas_caro = productos[0]
        for x in productos:
            suma += x["price"]
            stock += x["stock"]
            if ( mas_caro["price"] < x["price"]):
                mas_caro = x
            categoria = x["category"]
            por_categoria[categoria] = por_categoria.get(categoria, 0) + 1
    
        precio_medio = suma / total

    res = {
        "total" : total,
        "precio_medio" : precio_medio,
        "stock" : stock,
        "mas_caro" : mas_caro,
        "por_categoria" : por_categoria,
    }
    return res

def analizar_reviews(producto):
    lreviews = producto.get("reviews", [])
    nreviews = len(lreviews)

    res = {"num_reviews": nreviews,
                "media_reviews": None,
                "positivas": 0,
            }
    if nreviews != 0:
        suma = 0
        positivas = 0
        for review in lreviews:
            suma += review["rating"]
            if review["rating"] >=4:
                positivas += 1
            
        media = round(suma / nreviews, 2)
            
        res = {"num_reviews": nreviews,
                "media_reviews": media,
                "positivas": positivas,
            }
    return res


def generar_alertas(productos, umbral=5):

    alertas = []
    for prod in productos:
        stock = prod["stock"]
        if stock == 0:
            alerta = {
                "id_producto": prod['id'],
                "titulo": prod['title'],
                "tipo": "AGOTADO",
                "mensaje": "Sin unidades disponibles",
            }
            alertas.append(alerta)
        elif stock <= umbral:
            alerta = {
                "id_producto": prod['id'],
                "titulo": prod['title'],
                "tipo": "STOCK_BAJO",
                "mensaje": f"Quedan {stock} unidades",
            }
            alertas.append(alerta)

        if prod["rating"] < 3.0:
            alerta = {
                "id_producto": prod['id'],
                "titulo": prod['title'],
                "tipo": "VALORACION_BAJA",
                "mensaje": f"Valoracion {prod["rating"]} baja",
            }
            alertas.append(alerta)
            
    return alertas