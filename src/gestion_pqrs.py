import datetime
import pytz

def fecha_hora_colombia():
    zona = pytz.timezone("America/Bogota")
    return datetime.datetime.now(zona)

# Suma 30 dias calendario con las estructuras vistas en clase.
def fecha_maxima_respuesta(fecha_registro):
    anio = fecha_registro.year
    mes = fecha_registro.month
    dia = fecha_registro.day

    for i in range(30):
        dias_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0):
            dias_mes[1] = 29
        dia += 1
        if dia > dias_mes[mes - 1]:
            dia = 1
            mes += 1
            if mes > 12:
                mes = 1
                anio += 1

    return datetime.date(anio, mes, dia)


def completar_gestion(registro):
    fecha_registro = fecha_hora_colombia()
    fecha_maxima = fecha_maxima_respuesta(fecha_registro)
    estado = "Registrada"
    # Se conservan los primeros 17 campos recomendados en el documento.
    # Se agregan la fecha de registro y la de solucion para futuras estadisticas.
    return registro + [fecha_maxima, estado,
                       fecha_registro.strftime("%Y-%m-%d %H:%M:%S"), ""]

def transicion_valida(estado_actual, estado_nuevo):
    return ((estado_actual == "Registrada" and estado_nuevo == "En proceso") or
            (estado_actual == "En proceso" and estado_nuevo == "Solucionada"))