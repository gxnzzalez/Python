import funciones as f
from servidores import SERVIDORES

#f.mostrar_inventario([])

#identificador = int(input("id del servidor:"))
#encontrar = f.buscar_por_id(SERVIDORES, identificador)
#f.mostrar_inventario([encontrar])
# TypeError: string indices must be integers, not 'str'    La funcion esta recorriendo un diccionario en vez de una lista  []

#filtro = f.filtrar_por_estado(SERVIDORES, 'encendido')
#f.mostrar_inventario(filtro)

#roles = f.filtrar_por_rol(SERVIDORES, 'web')
#f.mostrar_inventario(roles)

#resumen = f.calcular_resumen(SERVIDORES)
#print(resumen)

#f.mostrar_resumen(SERVIDORES)

#f.mostrar_servicios(SERVIDORES[0])

#f.mostrar_servicios_empresa(SERVIDORES)

# conteo = f.contar_servicios_inactivos(SERVIDORES)
# print("Servicios inactivos en servidores encendidos:", conteo)

#f.cambiar_estado(SERVIDORES, 101, 'encendido')
try:
    f.cambiar_servicio(SERVIDORES, 101, 'ssh', 'inactivo')
except ValueError as e:
    print(f"Error:{e}")