import os
from gestion_pqrs import transicion_valida, fecha_hora_colombia

def ruta_datos(nombre):
    # Permite ejecutar el programa desde la carpeta raíz o desde src.
    if os.path.isdir("data"):
        return os.path.join("data", nombre)
    return os.path.join("..", "data", nombre)

def archivo_pqrs(tipo):
    archivos = {"Petición": "Peticion.txt", "Queja": "Queja.txt",
                "Reclamo": "Reclamo.txt", "Sugerencia": "Sugerencia.txt"}
    return ruta_datos(archivos[tipo])

def inicializar_archivos():
    for tipo in ["Petición", "Queja", "Reclamo", "Sugerencia"]:
        f = open(archivo_pqrs(tipo), "a")
        f.close()

def siguiente_id(archivo):
    ultimo_id = 0
    if os.path.exists(archivo):
        f = open(archivo, "r")
        registros = f.read().split("\n")
        f.close()
        for registro in registros:
            if registro.strip() != "":
                datos = registro.split("|")
                if int(datos[0]) > ultimo_id:
                    ultimo_id = int(datos[0])
    return ultimo_id + 1

# Protege el separador sin eliminar caracteres de la descripcion libre.
def codificar_campo(campo):
    return str(campo).replace("%", "%25").replace("|", "%7C").replace("\n", "%0A").replace("\r", "%0D")

def decodificar_campo(campo):
    return campo.replace("%0D", "\r").replace("%0A", "\n").replace("%7C", "|").replace("%25", "%")

def convertir_registro(registro):
    campos = []
    for campo in registro:
        campos.append(codificar_campo(campo))
    return "|".join(campos) + "\n"

def leer_registros(tipo):
    archivo = archivo_pqrs(tipo)
    registros = []
    if os.path.exists(archivo):
        f = open(archivo, "r")
        lineas = f.read().split("\n")
        f.close()
        for linea in lineas:
            if linea != "":
                registro = []
                for campo in linea.split("|"):
                    registro.append(decodificar_campo(campo))
                registros.append(registro)
    return registros

def guardar_registro(registro):
    if len(registro) != 19 or registro[16] != "Registrada":
        return False
    tipo = registro[8]
    ultimo_id = 0
    for anterior in leer_registros(tipo):
        if int(anterior[0]) > ultimo_id:
            ultimo_id = int(anterior[0])
    if int(registro[0]) != ultimo_id + 1:
        return False

    f = open(archivo_pqrs(tipo), "a")
    f.write(convertir_registro(registro))
    f.close()
    return True

def actualizar_estado(tipo, id_registro, estado_nuevo):
    registros = leer_registros(tipo)
    for registro in registros:
        if int(registro[0]) == int(id_registro):
            if not transicion_valida(registro[16], estado_nuevo):
                return False
            registro[16] = estado_nuevo
            if estado_nuevo == "Solucionada":
                registro[18] = fecha_hora_colombia().strftime("%Y-%m-%d %H:%M:%S")
            f = open(archivo_pqrs(tipo), "w")
            for dato in registros:
                f.write(convertir_registro(dato))
            f.close()
            return True
    return False

def todos_los_registros():
    registros = []
    for tipo in ["Petición", "Queja", "Reclamo", "Sugerencia"]:
        registros = registros + leer_registros(tipo)
    return registros

def buscar_registro(tipo, id_registro):
    for registro in leer_registros(tipo):
        if int(registro[0]) == int(id_registro):
            return registro
    return []