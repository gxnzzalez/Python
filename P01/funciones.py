
def mostrar_inventario(servidores):
    """Muestra la información básica de los servidores recibidos."""
    if not servidores:
        print("La lista esta vacia")
        return 
    print('-'*80)
    print(f"{'ID':<5}{'NOMBRE':<20}{'ROL':<20}{'ESTADO':<20}{'CPU':<5}{'RAM':<5}")
    print('-'*80)
    for x in servidores:
        cpu = f"{x["cpu"]}%"
        ram = f"{x["ram"]}%"
        print(f"{x["id"]:<5}{x["nombre"]:<20}{x["rol"]:<20}{x["estado"]:<20}{cpu:<5}{ram:<5}")


def buscar_por_id(servidores, identificador):
    """Devuelve el diccionario correspondiente o None si no existe."""
    for x in servidores:
        if identificador == x['id']:
            return x
    return None


def filtrar_por_estado(servidores, estado):
    """Devuelve una lista con los servidores del estado indicado."""
    resultados = []
    for x in servidores:
        if estado == x['estado']:
            resultados.append(x)
    return resultados
        
#return[x for x in servidores if x['estado'] == estado]

def filtrar_por_rol(servidores, rol):
    """Devuelve una lista con los servidores del rol indicado."""
    resultados = []
    for x in servidores:
        if rol == x['rol']:
            resultados.append(x)
    return resultados

def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    total = len(servidores)
    encendidos = 0
    apagados = 0
    disponibilidad = 0

    if total != 0:
        for x in servidores:
            if x['estado'] == "encendido":
                encendidos += 1
            else:
                apagados += 1
        disponibilidad = (encendidos / total)*100

    res = {
        "Total" : total,
        "Encendidos" : encendidos,
        "apagados" : apagados,
        "Disponibilidad" : disponibilidad,
    }
    return res

def mostrar_resumen(servidores):
    total = len(servidores)
    encendidos = 0
    apagados = 0
    disponibilidad = 0

    if total != 0:
        for x in servidores:
            if x['estado'] == "encendido":
                encendidos += 1
            else:
                apagados += 1
        disponibilidad = f"{(encendidos / total)*100}%"
        
        print(f"Total:{total}")
        print(f"Encendidos:{encendidos}")
        print(f"Apagados:{apagados}")
        print(f"Disponibilidad:{disponibilidad}")