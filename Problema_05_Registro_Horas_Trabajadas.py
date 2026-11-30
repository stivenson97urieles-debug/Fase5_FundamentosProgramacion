
# ==========================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programacion
# Codigo: 213022
# Grupo: 213022B_2204
#
# Fase 5 - Evaluacion Final POA
# Problema 5: Registro de horas trabajadas
#
# Estudiante: Stivenson Jose Urieles Ardila
# ==========================================================


# MATRIZ DE DATOS
# Cada fila contiene:
# [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]

matriz_recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 8, 8, 8, 8],
    ["Marta", 7.5, 7.5, 8, 8, 8],
    ["Carlos", 9, 9, 9, 9, 9]
]


# FUNCION 1: CALCULAR HORAS SEMANALES

def calcular_horas_semanales(recurso):
    total_horas = 0

    # Se recorren las cinco columnas correspondientes
    # a los dias laborales.
    for dia in range(1, 6):
        total_horas += recurso[dia]

    return total_horas


# FUNCION 2: CLASIFICAR LA JORNADA LABORAL

def clasificar_jornada(total_horas):

    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"


# FUNCION 3: MOSTRAR LOS RESULTADOS

def mostrar_resultados(matriz):

    print("\n==============================================")
    print("       REGISTRO DE HORAS TRABAJADAS")
    print("==============================================")

    print("{:<12} {:<18} {:<20}".format(
        "Recurso", "Horas semanales", "Clasificacion"
    ))

    print("----------------------------------------------")

    # Se recorren todos los recursos de la matriz.
    for recurso in matriz:

        total = calcular_horas_semanales(recurso)

        jornada = clasificar_jornada(total)

        print("{:<12} {:<18.2f} {:<20}".format(
            recurso[0], total, jornada
        ))

    print("==============================================")


# FUNCION PRINCIPAL

def main():

    mostrar_resultados(matriz_recursos)


# INICIO DE LA EJECUCION

if __name__ == "__main__":
    main()
