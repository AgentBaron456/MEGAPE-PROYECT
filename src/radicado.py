from archivos import ruta_datos

# Marco ASCII de 120 caracteres: 118 interiores y dos bordes.
def borde_radicado():
    return "+" + "-" * 118 + "+\n"

def linea_radicado(texto, centrado=False):
    texto = str(texto).replace("\n", " ").replace("\r", " ").replace("\t", " ")
    resultado = ""
    # Divide los textos largos sin perder caracteres.
    if texto == "":
        return "|" + " " * 118 + "|\n"
    for i in range(0, len(texto), 116):
        parte = texto[i:i + 116]
        if centrado:
            resultado += "|" + parte.center(118) + "|\n"
        else:
            resultado += "| " + parte.ljust(116) + " |\n"
    return resultado

def imprimir_radicado(registro, consulta=False):
    texto = borde_radicado()
    texto += linea_radicado("COMPROBANTE DE RADICACION PQRS", True)
    texto += linea_radicado("MEPEGA - Universidad de Antioquia", True)
    texto += borde_radicado()
    texto += linea_radicado("DATOS DEL RADICADO", True)
    texto += linea_radicado("ID: " + str(registro[0]).zfill(6))
    texto += linea_radicado("Fecha y hora de radicacion: " + str(registro[9]))
    texto += linea_radicado("Fecha y hora de registro: " + str(registro[17]))
    texto += linea_radicado("Estado: " + registro[16])
    texto += linea_radicado("Fecha maxima de respuesta: " + str(registro[15]))
    texto += borde_radicado()
    texto += linea_radicado("DATOS DEL SOLICITANTE", True)
    texto += linea_radicado("Nombre: " + registro[1])
    texto += linea_radicado("Documento: " + registro[2] + " " + registro[3])
    texto += linea_radicado("Telefono: " + registro[4] + " " + registro[5])
    texto += linea_radicado("Correo: " + registro[6])
    direccion = registro[7]
    if direccion == "":
        direccion = "N/A"
    texto += linea_radicado("Direccion: " + direccion)
    texto += borde_radicado()
    texto += linea_radicado("CLASIFICACION", True)
    texto += linea_radicado("Tipo de solicitud: " + registro[8])
    texto += linea_radicado("Canal: " + registro[10])
    texto += linea_radicado("Mascota: " + registro[13])
    texto += linea_radicado("Campus: " + registro[14])
    texto += borde_radicado()
    texto += linea_radicado("RESUMEN", True)
    texto += linea_radicado("Asunto: " + registro[11])
    texto += borde_radicado()

    prefijo = "Radicado_"
    if consulta:
        prefijo = "Consulta_"
    nombre = prefijo + registro[8] + "_" + str(registro[0]).zfill(6) + ".txt"
    nombre = ruta_datos(nombre)
    f = open(nombre, "w")
    f.write(texto)
    f.close()
    print(texto)
    return nombre