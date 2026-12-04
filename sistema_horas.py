
# ==========================================
# PROYECTO: SISTEMA DE CALCULO DE HORAS LABORALES
# FASE 5 - UNAD
# ==========================================


# ==========================================
# MATRIZ DE TRABAJADORES
# Nombre, Lunes, Martes, Miercoles, Jueves y Viernes
# ==========================================

trabajadores = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 9, 9, 8],
    ["Maria", 7, 8, 8, 8, 8],
    ["Pedro", 10, 9, 9, 9, 8]
]


# ==========================================
# MOSTRAR TITULO DEL PROGRAMA
# ==========================================

print("======================================")
print(" SISTEMA DE HORAS LABORALES")
print("======================================")

print("\nMatriz de trabajadores:")
print(trabajadores)


# ==========================================
# FUNCION PARA CALCULAR LAS HORAS SEMANALES
# ==========================================

def calcular_horas(trabajador):

    total = 0

    for hora in trabajador[1:]:
        total += hora

    return total


# ==========================================
# FUNCION PARA CLASIFICAR LA JORNADA
# ==========================================

def clasificar_jornada(total):

    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"


# ==========================================
# FUNCION PARA VALIDAR LAS HORAS
# ==========================================

def validar_horas(trabajador):

    for hora in trabajador[1:]:

        if hora < 0:
            return False

    return True


# ==========================================
# FUNCION PARA VALIDAR DATOS NUMERICOS
# ==========================================

def validar_dato_numerico(dato):

    try:
        float(dato)
        return True

    except ValueError:
        return False


# ==========================================
# FUNCION PARA MOSTRAR LOS RESULTADOS
# ==========================================

def mostrar_resultados(trabajadores):

    print("\nResultados de la jornada laboral:")
    print("--------------------------------------")

    for trabajador in trabajadores:

        if validar_horas(trabajador):

            total = calcular_horas(trabajador)

            clasificacion = clasificar_jornada(total)

            print(trabajador[0], "trabajo", total,
                  "horas -", clasificacion)

        else:

            print(trabajador[0], "tiene horas invalidas")


# ==========================================
# EJECUTAR LA FUNCION PRINCIPAL
# ==========================================

mostrar_resultados(trabajadores)


