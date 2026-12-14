FICHERO = "config.ini"

contador = 0
try:
    with open(FICHERO, "r") as f:
        for x in f:
            x = x.strip()
            if "ip" in x:
                lista = x.split("=")
            ontador += 1
except FileNotFoundError:
    print(f"Error, el fichero {FICHERO} no existe")
print(f"El fichero tiene: {contador} lineas")
print(f"IP: {lista[1]}")

        