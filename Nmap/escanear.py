
import subprocess
import xml.etree.ElementTree as ET
import csv

# Ejecutar el escaneo Nmap
resultado = subprocess.run(
    ["nmap", "-sV", "-p", "1716,33725", "127.0.0.1", "-oX", "-"],
    capture_output=True,
    text=True,
    check=True
)

# Leer los resultados XML de Nmap
raiz = ET.fromstring(resultado.stdout)

# Crear el archivo CSV
with open("resultado11.csv", "w", newline="", encoding="utf-8-sig") as archivo:
    escritor = csv.writer(archivo, delimiter=";")

    escritor.writerow([
        "Puerto",
        "Estado",
        "Protocolo",
        "Servicio",
        "Producto"
    ])

    for puerto in raiz.findall(".//port"):
        estado = puerto.find("state")
        servicio = puerto.find("service")

        escritor.writerow([
            puerto.get("portid"),
            estado.get("state") if estado is not None else "",
            puerto.get("protocol"),
            servicio.get("name") if servicio is not None else "",
            servicio.get("product", "") if servicio is not None else ""
        ])

print("Escaneo terminado. Archivo creado: resultado11.csv")
