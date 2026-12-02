from validaciones import solicitar_fecha_radicacion, solicitar_hora_radicacion

# Muestra los valores permitidos y solicita una opción válida.
def seleccionar_opcion(mensaje, opciones):
    print(mensaje)
    for i in range(len(opciones)):
        print(i + 1, "-", opciones[i])

    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= len(opciones):
                return opciones[opcion - 1]
        except ValueError:
            print("Ingrese un número entero.")

        print("Seleccione una de las opciones disponibles.")

# Tipo de solicitud: se selecciona antes de calcular el ID de registro.
def seleccionar_tipo_solicitud():
    tipos_solicitud = ["Petición", "Queja", "Reclamo", "Sugerencia"]
    return seleccionar_opcion("Tipo de solicitud:", tipos_solicitud)

#Validaciones de información de la PQRS e información relacionada.
def registrar_informacion_pqrs(tipo_solicitud=""):
    #Tipo de solicitud
    tipos_solicitud = ["Petición", "Queja", "Reclamo", "Sugerencia"]
    if tipo_solicitud not in tipos_solicitud:
        tipo_solicitud = seleccionar_tipo_solicitud()

    #Fecha de radicación
    fecha_radicacion = solicitar_fecha_radicacion()
    hora = solicitar_hora_radicacion(fecha_radicacion)
    fecha_radicacion = str(fecha_radicacion) + " " + hora

    #Canal de recepción
    canales = ["Presencial", "Correo electrónico", "Página web",
               "Teléfono", "Redes sociales", "Otro"]
    canal_recepcion = seleccionar_opcion("Canal de recepción:", canales)

    #Asunto o título
    while True:
        asunto = input("Asunto o título: ").strip()
        valido = True

        for caracter in asunto:
            if not caracter.isalnum() and caracter not in " .,;:¿?¡!()-'\"/":
                valido = False

        if 5 <= len(asunto) <= 150 and valido:
            break
        print("Ingrese un asunto de 5 a 150 caracteres con signos de puntuación básicos.")

    # Descripción detallada de la solicitud (texto libre)
    while True:
        descripcion = input("Descripción detallada: ").strip()
        if 20 <= len(descripcion) <= 2000:
            break
        print("Ingrese una descripción de entre 20 y 2000 caracteres.")

    # Tipo de mascota
    mascotas = ["Perro", "Gato"]
    tipo_mascota = seleccionar_opcion("Tipo de mascota:", mascotas)

    # Campus relacionado
    campus = ["Campus Medellín - Ciudad Universitaria",
              "Campus Medellín - Ciudadela Robledo",
              "Campus en el Área de la salud",
              "Campus Medellín - Sede de Posgrado",
              "Campus Medellín - Edificio San Ignacio",
              "Campus Medellín - Antigua Escuela de Derecho",
              "Campus Medellín - Edificio Antioquia",
              "Campus Medellín - Casas Patrimoniales",
              "Campus Medellín - Edificio de Extensión"]
    campus_relacionado = seleccionar_opcion("Campus relacionado:", campus)

    # Se devuelven los siete campos para completar el registro.
    return [tipo_solicitud, fecha_radicacion, canal_recepcion, asunto,
            descripcion, tipo_mascota, campus_relacionado]

# Ejemplo de uso individual:
# informacion = registrar_informacion_pqrs()
# print(informacion)
