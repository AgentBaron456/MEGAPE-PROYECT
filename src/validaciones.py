import datetime
import pytz


def solo_numeros(texto):
    if texto == "":
        return False
    for caracter in texto:
        if caracter not in "0123456789":
            return False
    return True

def nombre_valido(nombre):
    contiene_letras = False
    for caracter in nombre:
        if caracter.isalpha():
            contiene_letras = True
        elif caracter not in " '-":
            return False
    return 3 <= len(nombre) <= 100 and contiene_letras


def telefono_valido(telefono):
    return len(telefono) == 10 and solo_numeros(telefono)


def correo_valido(correo):
    if len(correo) > 254 or correo.count("@") != 1:
        return False
    partes = correo.split("@")
    usuario = partes[0]
    dominio = partes[1]
    if usuario == "" or dominio == "":
        return False
    if usuario.startswith(".") or usuario.endswith(".") or ".." in usuario:
        return False
    for caracter in usuario:
        if not caracter.isalnum() and caracter not in "._+-":
            return False
    partes_dominio = dominio.split(".")
    if len(partes_dominio) < 2:
        return False
    for parte in partes_dominio:
        if parte == "" or len(parte) > 63:
            return False
        if parte.startswith("-") or parte.endswith("-"):
            return False
        for caracter in parte:
            if not caracter.isalnum() and caracter != "-":
                return False
    extension = partes_dominio[-1]
    return len(extension) >= 2 and extension.isalpha()

def solicitar_fecha_radicacion():
    while True:
        fecha = input("Fecha de radicación (DD/MM/AAAA): ").strip()
        partes = fecha.split("/")
        if len(partes) != 3:
            print("Ingrese la fecha en formato DD/MM/AAAA.")
        elif len(partes[0]) != 2 or len(partes[1]) != 2 or len(partes[2]) != 4:
            print("Ingrese la fecha en formato DD/MM/AAAA.")
        elif not solo_numeros(partes[0]) or not solo_numeros(partes[1]) or not solo_numeros(partes[2]):
            print("Ingrese únicamente números y separadores /.")
        else:
            try:
                fecha_radicacion = datetime.date(int(partes[2]), int(partes[1]), int(partes[0]))
                zona = pytz.timezone("America/Bogota")
                ahora = datetime.datetime.now(zona)
                hoy = datetime.date(ahora.year, ahora.month, ahora.day)
                if fecha_radicacion <= hoy:
                    return fecha_radicacion
                print("La fecha de radicación no puede ser futura.")
            except ValueError:
                print("La fecha ingresada no existe.")


def solicitar_hora_radicacion(fecha):
    while True:
        hora = input("Hora de radicación (HH:MM, formato 24 horas): ").strip()
        partes = hora.split(":")
        if len(partes) == 2:
            if len(partes[0]) == 2 and len(partes[1]) == 2 and solo_numeros(partes[0]) and solo_numeros(partes[1]):
                hh = int(partes[0])
                mm = int(partes[1])
                if 0 <= hh <= 23 and 0 <= mm <= 59:
                    ahora = datetime.datetime.now(pytz.timezone("America/Bogota"))
                    hoy = datetime.date(ahora.year, ahora.month, ahora.day)
                   
                    hora_actual = int(ahora.strftime("%H"))
                    minuto_actual = int(ahora.strftime("%M"))

                    if fecha < hoy or (fecha == hoy and (hh, mm) <= (hora_actual, minuto_actual)):
                        return hora
        print("Ingrese una hora válida y no futura.")
