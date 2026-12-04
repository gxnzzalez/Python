import funciones as f
from servidores import SERVIDORES

#f.mostrar_inventario(SERVIDORES)
#f.buscar_por_id(SERVIDORES, 101)
# identificador = int(input("id del servidor:"))
# encontrar = f.buscar_por_id(SERVIDORES, identificador)
# f.mostrar_inventario([encontrar])

filtrado = f.filtrar_servidores(SERVIDORES, estado=None, rol='web', cpu_min=None)
f.mostrar_inventario(filtrado)