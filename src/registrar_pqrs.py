from archivos import siguiente_id
from validaciones import solo_numeros, nombre_valido, telefono_valido, correo_valido

def registrar_datos_solicitante(archivo):
    id_registro = siguiente_id(archivo)

    # Nombre completo
    while True:
        nombre = input("Nombre completo: ").strip()
        if nombre_valido(nombre):
            break
        print("Nombre inválido. Ingrese entre 3 y 100 caracteres permitidos.")

    # Tipo de documento
    documentos = ["CC", "TI", "CE", "PP", "NIT"]
    print("CC: Cédula de ciudadanía")
    print("TI: Tarjeta de identidad")
    print("CE: Cédula de extranjería")
    print("PP: Pasaporte")
    print("NIT: Número de identificación tributaria")

    while True:
        tipo_documento = input("Tipo de documento: ").strip().upper()
        if tipo_documento in documentos:
            break
        print("Seleccione un tipo de documento válido.")

    # Número de documento
    while True:
        numero_documento = input("Número de documento: ")
        if 3 <= len(numero_documento) <= 15 and solo_numeros(numero_documento):
            break
        print("Ingrese entre 3 y 15 dígitos.")

    # Tipo de teléfono
    tipos_telefono = ["Celular", "Fijo", "Corporativo", "Otro"]
    print("Tipos de teléfono: Celular, Fijo, Corporativo, Otro")

    while True:
        tipo_telefono = input("Tipo de teléfono: ").strip().capitalize()
        if tipo_telefono in tipos_telefono:
            break
        print("Seleccione un tipo de teléfono válido.")

    # Teléfono de contacto
    while True:
        telefono = input("Teléfono de contacto: ")
        if telefono_valido(telefono):
            break
        print("Ingrese exactamente 10 dígitos.")

    # Correo electrónico
    while True:
        correo = input("Correo electrónico: ").strip()
        if correo_valido(correo):
            break
        print("Ingrese un correo válido de máximo 254 caracteres.")

    # Dirección (opcional)
    while True:
        direccion = input("Dirección (opcional, Enter para omitir): ").strip()
        if direccion == "":
            break

        valido = True
        for caracter in direccion:
            if not caracter.isalnum() and caracter not in " #-./":
                valido = False

        if 5 <= len(direccion) <= 200 and valido:
            break
        print("Ingrese una dirección válida de entre 5 y 200 caracteres.")

    # Devuelve los campos para completar la PQRS antes de guardarla.
    return [id_registro, nombre, tipo_documento, numero_documento,
            tipo_telefono, telefono, correo, direccion]


# Ejemplo de uso (cuando ya se conozca el tipo de solicitud):
# datos = registrar_datos_solicitante("Peticion.txt")
