# ==============================================================================
# EJERCICIO 1 (1,25 puntos) - Listado formateado
# ==============================================================================
def mostrar_inventario(servidores):
    """Muestra en una tabla alineada: ID, NOMBRE, IP, ROL, ESTADO, CPU% y RAM%.

    Requisitos:
    - Si `servidores` está vacía, imprime "No hay servidores en el inventario."
      y termina.
    - Usa f-strings para alinear columnas.
    """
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


# ==============================================================================
# EJERCICIO 2 (1,50 puntos) - Búsqueda y filtrado combinable
# ==============================================================================
def buscar_por_id(servidores, identificador):
    """Devuelve el diccionario correspondiente o None si no existe."""
    for x in servidores:
        if identificador == x['id']:
            return x
    return None


def filtrar_servidores(servidores, estado=None, rol=None, cpu_min=None):
    """Devuelve una NUEVA lista con los servidores que cumplan los filtros activos.

    Requisitos:
    - No modifiques la lista original `servidores`.
    - `estado`: coincidencia exacta sin distinguir mayúsculas/minúsculas.
    - `rol`: coincidencia exacta sin distinguir mayúsculas/minúsculas.
    - `cpu_min`: servidores con cpu >= cpu_min.
    - Si un parámetro es None, ese filtro no se aplica.
    - Todos los filtros activos se combinan con lógica Y (and).
    """
    resultado = [] 
    for x in servidores:
        if ( estado == None or estado.lower == x['estado'].lower) and ( rol == None or rol.lower == x['rol'].lower) and (cpu_min is None or x['cpu'] >= cpu_min):
            resultado.append(x)
    return resultado   


# ==============================================================================
# EJERCICIO 3 (1,75 puntos) - Estadísticas y agrupación por clave
# ==============================================================================
def calcular_estadisticas(servidores):
    """Devuelve un diccionario con las estadísticas globales del parque:
    - 'total': int -> número total de servidores.
    - 'encendidos': int -> cantidad de servidores en estado 'encendido'.
    - 'apagados': int -> cantidad de servidores en estado 'apagado'.
    - 'cpu_media_encendidos': float -> media de CPU SOLO de los servidores
      encendidos, redondeada a 2 decimales (0.0 si no hay encendidos).
    - 'mas_cargado': dict | None -> diccionario del servidor encendido con mayor
      RAM (o None si no hay ningún servidor encendido).
    - 'por_rol': dict -> diccionario {rol: cantidad_de_servidores}.

    Nota: Debe funcionar también si `servidores` es una lista vacía [].
    """
    pass


# ==============================================================================
# EJERCICIO 4 (1,50 puntos) - Diccionarios anidados
# ==============================================================================
def contar_servicios_inactivos(servidores):
    """Cuenta cuántos servicios están 'inactivo' en servidores 'encendido'."""
    pass


def listar_servidores_con_servicio(servidores, nombre_servicio, solo_activos=False):
    """Devuelve una lista con los NOMBRES (str) de los servidores que tienen
    instalado `nombre_servicio` (sin distinguir mayúsculas/minúsculas).

    - Si `solo_activos` es True, además el servicio debe estar en estado 'activo'.
    - Nota: No importa si el servidor está encendido o apagado, solo si tiene
      el servicio registrado (y activo si se solicita).
    """
    pass


# ==============================================================================
# EJERCICIO 5 (1,50 puntos) - Detección de incidencias (Estilo P02 sobre P01)
# ==============================================================================
def generar_alertas(servidores, umbral_cpu=85, umbral_ram=90):
    """Recorre los servidores ENCENDIDOS y devuelve una lista de diccionarios
    de alerta con las claves: 'id', 'nombre', 'tipo' y 'mensaje'.

    Reglas (solo se evalúan en servidores cuyo estado == 'encendido'):
    1. Si cpu >= umbral_cpu -> tipo 'CPU_ALTA'
    2. Si ram >= umbral_ram -> tipo 'RAM_ALTA'
    3. Si el servidor tiene algún servicio con estado 'inactivo' ->
       tipo 'SERVICIO_CAIDO' (un diccionario de alerta por cada servicio caído,
       indicando el nombre del servicio en 'mensaje').

    Nota: Un mismo servidor encendido puede generar varias alertas distintas.
    Los servidores apagados NO generan alertas.
    """
    pass


# ==============================================================================
# EJERCICIO 6 (1,50 puntos) - Modificación de estados y excepciones
# ==============================================================================
def cambiar_estado_servidor(servidores, identificador, nuevo_estado):
    """Cambia el estado de un servidor entre 'encendido' y 'apagado'.

    Excepciones:
    - Si `nuevo_estado` no es 'encendido' ni 'apagado':
      raise ValueError("Estado de servidor no válido.")
    - Si `identificador` no existe:
      raise ValueError("No existe un servidor con ese ID.")
    """
    pass


def cambiar_estado_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
    """Cambia el estado de un servicio entre 'activo' e 'inactivo'.

    Excepciones:
    - Si `nuevo_estado` no es 'activo' ni 'inactivo':
      raise ValueError("Estado de servicio no válido.")
    - Si `identificador` no existe:
      raise ValueError("No existe un servidor con ese ID.")
    - Si el servidor está 'apagado':
      raise ValueError("No se puede modificar un servicio con el servidor apagado.")
    - Si `nombre_servicio` no está registrado en ese servidor:
      raise ValueError("El servicio no está instalado en este equipo.")
    """
    pass


# ==============================================================================
# EJERCICIO 7 (1,00 punto) - Menú interactivo con control de excepciones
# ==============================================================================
def menu():
    """Menú principal en bucle hasta que el usuario elija 0.

    Opciones:
    1. Mostrar inventario completo
    2. Buscar servidor por ID
    3. Filtrar servidores (por estado, rol y CPU mínima; Enter para omitir)
    4. Mostrar estadísticas globales
    5. Consultar servidores por servicio instalado
    6. Mostrar alertas de sistemas
    7. Cambiar estado de un servidor
    8. Cambiar estado de un servicio
    0. Salir

    Requisitos:
    - Usa `try / except ValueError` para capturar tanto errores de conversión
      numérica (`int()`, `float()`) como los `ValueError` lanzados por tus
      funciones sin que el programa se cierre.
    """
    pass


if __name__ == "__main__":
    # Puedes descomentar estas pruebas rápidas o lanzar menu() directamente:
    # mostrar_inventario(SERVIDORES)
    # print("Inactivos en encendidos:", contar_servicios_inactivos(SERVIDORES))
    menu()