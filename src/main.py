from registrar_pqrs import registrar_datos_solicitante
from informacion_pqrs import seleccionar_tipo_solicitud, registrar_informacion_pqrs, seleccionar_opcion
from gestion_pqrs import completar_gestion
from archivos import inicializar_archivos, archivo_pqrs, guardar_registro, todos_los_registros, buscar_registro, actualizar_estado
from radicado import imprimir_radicado
from validaciones import solo_numeros
from reportes import mostrar_estadisticas, mostrar_identificacion

def registrar_pqrs():
    tipo = seleccionar_tipo_solicitud()
    datos = registrar_datos_solicitante(archivo_pqrs(tipo))
    informacion = registrar_informacion_pqrs(tipo)
    registro = completar_gestion(datos + informacion)

    if guardar_registro(registro):
        imprimir_radicado(registro)
        print("PQRS registrada correctamente.")
    else:
        print("No fue posible guardar el registro.")

def solicitar_id():
    while True:
        dato = input("ID de registro: ").strip()
        if solo_numeros(dato) and int(dato) > 0:
            return int(dato)
        print("Ingrese un ID positivo.")

def consultar_pqrs():
    opcion = seleccionar_opcion("Consultar PQRS:", ["Todas", "Activas", "Por ID y tipo"])
    if opcion == "Por ID y tipo":
        tipo = seleccionar_tipo_solicitud()
        registro = buscar_registro(tipo, solicitar_id())
        if registro == []:
            print("No se encontró el registro.")
        else:
            imprimir_radicado(registro, True)
    else:
        cantidad = 0
        for registro in todos_los_registros():
            if opcion == "Todas" or registro[16] != "Solucionada":
                mostrar_identificacion(registro)
                print("Asunto:", registro[11], "- Vence:", registro[15])
                cantidad += 1
        print("Total de registros:", cantidad)
        if cantidad > 0:
            if seleccionar_opcion("¿Generar comprobante de consulta?", ["Sí", "No"]) == "Sí":
                tipo = seleccionar_tipo_solicitud()
                registro = buscar_registro(tipo, solicitar_id())
                if registro == [] or (opcion == "Activas" and registro[16] == "Solucionada"):
                    print("No se encontró el registro en esta consulta.")
                else:
                    imprimir_radicado(registro, True)

def registrar_cambio():
    tipo = seleccionar_tipo_solicitud()
    id_registro = solicitar_id()
    registro = buscar_registro(tipo, id_registro)
    if registro == []:
        print("No se encontró el registro.")
        return
    print("Estado actual:", registro[16])
    if registro[16] == "Solucionada":
        print("La PQRS ya está solucionada.")
        return
    estado = seleccionar_opcion("Nuevo estado:", ["En proceso", "Solucionada"])
    if actualizar_estado(tipo, id_registro, estado):
        print("Estado actualizado correctamente.")
    else:
        print("Cambio no permitido. Respete el orden de los estados.")

inicializar_archivos()

while True:
    print("\nGESTOR DE PQRS")
    print("1. Registrar PQRS")
    print("2. Consultar PQRS")
    print("3. Registrar cambio en PQRS")
    print("4. Estadísticas")
    print("5. Salir")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        registrar_pqrs()
    elif opcion == "2":
        consultar_pqrs()
    elif opcion == "3":
        registrar_cambio()
    elif opcion == "4":
        mostrar_estadisticas()
    elif opcion == "5":
        break
    else:
        print("Opción inválida.")
