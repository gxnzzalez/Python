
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

# def calcular_resumen(servidores):
#     """Devuelve un diccionario con las estadísticas globales."""
#     total = len(servidores)
#     encendidos = 0
#     apagados = 0
#     disponibilidad = 0

#     if total != 0:
#         for x in servidores:
#             if x['estado'] == "encendido":
#                 encendidos += 1
#             else:
#                 apagados += 1
#         disponibilidad = (encendidos / total)*100

#     res = {
#         "Total" : total,
#         "Encendidos" : encendidos,
#         "apagados" : apagados,
#         "Disponibilidad" : disponibilidad,
#     }
#     return res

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


def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    total = len(servidores)
    lencendidos = filtrar_por_estado(servidores, "encendido")
    encendidos = len(lencendidos)
    apagados = total - encendidos
    suma_cpu = 0
    for x in servidores:
        if x['estado'] == "encendido":
            suma_cpu += x['cpu']
    cpu_media = suma_cpu / encendidos

    suma_ram = 0
    for x in servidores:
        if x['estado'] == "encendido":
            suma_ram += x['ram']
    ram_media = suma_ram / encendidos
    
    if total != 0:
        disponibilidad = ( encendidos / total )* 100
    else:
        disponibilidad = 0.0

    disponi = f"{(disponibilidad)}%"
    cpuu = f"{(cpu_media):.2f}%"
    ramm = f"{(ram_media):.2f}%"
    res = {
        "total": total,
        "encendidos": encendidos,
        "apagados": apagados,
        "disponibilidad": disponi,
        "cpu_media": cpuu,
        "ram_media": ramm,
    }
    return res


def mostrar_resumen(servidores):
    """Presenta las estadísticas de forma legible."""
    diccionario = calcular_resumen(servidores)
    print(f"Total: {diccionario['total']}")
    print(f"Encendidos: {diccionario['encendidos']}")
    print(f"Apagados: {diccionario['apagados']}")
    print(f"Disponibilidad: {diccionario['disponibilidad']}")
    print(f"CPU_media: {diccionario['cpu_media']}")
    print(f"RAM_media: {diccionario['ram_media']}")


def mostrar_servicios(servidor):
    servicios = servidor.get('servicios',{})
    for servicio, estado in servicios.items():
        print(f"Servicio:{servicio:<10} Estado:{estado:<5}")



def mostrar_servicios_empresa(servidores):
    """Muestra los servicios y su estado de todos los servidores."""
    for x in servidores:
        print(x['id'],":")
        mostrar_servicios(x)



def contar_servicios_inactivos(servidores):
    """Cuenta servicios inactivos en servidores encendidos.
       y lo devuelve como resultado"""
    contador = 0
    for x in servidores:
        if x.get('estado') == 'encendido':
            servicios = x.get('servicios', {})
            for servicio, estado_servicio in servicios.items():
                if estado_servicio == 'inactivo':
                    contador += 1
                    
    return contador

def cambiar_estado(servidores, identificador, nuevo_estado):
    """Simula un cambio entre 'encendido' y 'apagado'."""
    for x in servidores:
        if identificador == x['id']:
            if x['estado'] == 'encendido':
                if nuevo_estado in ['encendido', 'apagado']:
                    x['estado'] = nuevo_estado
                    print("Servidor",x['id'],":", x['estado'])
                else:
                    raise ValueError(f"Estado{nuevo_estado} no permitido")
            else:
                print("Servidor",x['id'], "no se puede cambiar")
            return

    raise ValueError("No existe un servidor con ese ID.")


def cambiar_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
    """Simula un cambio entre 'activo' e 'inactivo'."""

    if nuevo_estado not in ['activo', 'inactivo']:
        raise ValueError("Estado de servicio no válido.")

    for x in servidores:
        if identificador == x['id']:

            if x['estado'] != 'encendido':
                raise ValueError("El servidor debe estar encendido.")

            servicios = x.get('servicios', {})

            if nombre_servicio in servicios:
                servicios[nombre_servicio] = nuevo_estado
                print("Servicio:", nombre_servicio, "-", nuevo_estado)
                return

            raise ValueError("No existe ese servicio en el servidor.")

    raise ValueError("No existe un servidor con ese ID.")


# APARTADO08

# def mostrar_menu():
#     print("=== CONSOLA DE INVENTARIO LINUX ===")
#     print("1. Ver inventario \n2. Buscar servidor por ID \n3. Filtrar por rol\n4. Resumen de la infraestructura\n5. Ver servicios de un servidor\n6. Cambiar estado de un servidor\n7. Cambiar estado de un servicio\n0. Salir")

# def menu():
#     while True:
#         mostrar_menu()
#         opcion = int(input("Elige una opcion: "))
#         match opcion:
#             case 1:
#                 print("Has elegido la opcion 1")
#                 mostrar_inventario(SERVIDORES)
#             case 2:
#                 print("Has elegido la opcion 2")
#                 id = int(input("Ingresa el id del servidor: "))
#                 servidor = [buscar_por_id(SERVIDORES, id)]
#                 if servidor:
#                     mostrar_inventario(servidor)
#                 else:
#                     print("No se encontro ningun servidor con ese ID")
#             case 3:
#                 print("Has elegido la opcion 3")
#                 rol = input("Ingrese el rol del servidor: ")
#                 servidor = filtrar_por_rol(SERVIDORES, rol)
#                 if rol:
#                     mostrar_inventario(servidor)
#                 else:
#                     print("No se encontro ningun servidor con ese rol")
#             case 4:
#                 print("Has elegido la opcion 4")
#                 mostrar_resumen(SERVIDORES)
#             case 5:
#                 print("Has elegido la opcion 5")
#                 numero = int(input("Ingresa el numero del servidor: "))
#                 mostrar_servicios(SERVIDORES[numero])
#             case 6:
#                 print("Has elegido la opcion 6")
#             case 7:
#                 print("Has elegido la opcion 7")
#             case 8:
#                 print("Has elegido la opcion 8")
#             case 0:
#                 return
#             case _:
#                 print("No ha indicado ninguna opcion contemplada")