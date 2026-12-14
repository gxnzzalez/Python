FICHERO = "mi_log.txt"

name = input("Nombre: ")
msg = input("Mensaje: ")
try:
    with open(FICHERO, "a") as f:
        contenido = f.write(f"[{name}]: {msg}\n")

except FileNotFoundError:
  print(f"¡Error! El fichero '{FICHERO}' no existe.")