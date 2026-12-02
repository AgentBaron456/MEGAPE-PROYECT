from archivos import todos_los_registros
from gestion_pqrs import fecha_hora_colombia


# Convierte una fecha AAAA-MM-DD a un número de días calendario acumulados.
# Así se pueden restar fechas sin utilizar métodos no vistos en clase.
def numero_dias(fecha):
    partes = str(fecha)[:10].split("-")
    anio = int(partes[0])
    mes = int(partes[1])
    dia = int(partes[2])
    anteriores = anio - 1
    total = anteriores * 365 + anteriores // 4 - anteriores // 100 + anteriores // 400
    dias_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0):
        dias_mes[1] = 29
    for i in range(mes - 1):
        total += dias_mes[i]
    return total + dia


def calcular_estadisticas(registros, hoy, dias_alerta=5):
    tipos = {"Petición": 0, "Queja": 0, "Reclamo": 0, "Sugerencia": 0}
    mascotas = {"Perro": 0, "Gato": 0}
    estados = {"Registrada": 0, "En proceso": 0, "Solucionada": 0}
    total_dias = 0
    solucionadas = 0
    antiguos = []
    fecha_antigua = ""
    por_vencer = []
    vencidas = []

    for registro in registros:
        tipos[registro[8]] += 1
        mascotas[registro[13]] += 1
        estados[registro[16]] += 1

        if registro[16] == "Solucionada":
            if registro[18] != "":
                total_dias += numero_dias(registro[18]) - numero_dias(registro[17])
                solucionadas += 1
        else:
            fecha = str(registro[9])[:10]
            if fecha_antigua == "" or fecha < fecha_antigua:
                fecha_antigua = fecha
                antiguos = [registro]
            elif fecha == fecha_antigua:
                antiguos.append(registro)

            restantes = numero_dias(registro[15]) - numero_dias(hoy)
            if restantes < 0:
                vencidas.append([registro, restantes])
            elif restantes <= dias_alerta:
                por_vencer.append([registro, restantes])

    promedio = "N/A"
    if solucionadas > 0:
        promedio = round(total_dias / solucionadas)
    return [promedio, tipos, mascotas, estados, antiguos, por_vencer, vencidas]


def mostrar_identificacion(registro):
    print(registro[8], "- ID:", str(registro[0]).zfill(6), "-", registro[16])


def mostrar_estadisticas():
    resultado = calcular_estadisticas(todos_los_registros(), fecha_hora_colombia())
    print("\nESTADISTICAS DE PQRS")
    print("1. Promedio de días calendario de respuesta:", resultado[0])
    print("2. Cantidad por tipo de solicitud:")
    for tipo in resultado[1]:
        print(tipo, ":", resultado[1][tipo])
    print("3. Cantidad por tipo de mascota:")
    for mascota in resultado[2]:
        print(mascota, ":", resultado[2][mascota])
    print("4. Cantidad por estado:")
    for estado in resultado[3]:
        print(estado, ":", resultado[3][estado])
    print("5. PQRS activas más antiguas (fecha de radicación):")
    if len(resultado[4]) == 0:
        print("No hay PQRS activas.")
    for registro in resultado[4]:
        mostrar_identificacion(registro)
        print("Fecha de radicación:", registro[9])
    print("6. PQRS activas por vencer (0 a 5 días) y vencidas:")
    print("Por vencer:", len(resultado[5]))
    for dato in resultado[5]:
        mostrar_identificacion(dato[0])
        print("Días restantes:", dato[1])
    print("Vencidas:", len(resultado[6]))
    for dato in resultado[6]:
        mostrar_identificacion(dato[0])
        print("Días de atraso:", -dato[1])
