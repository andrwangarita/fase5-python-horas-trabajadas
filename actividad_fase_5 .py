# ---------------------------------------------------------
# Programa: Registro de horas trabajadas por un equipo
# Descripción:
# Solicita el nombre de 4 recursos y las horas trabajadas
# de lunes a viernes. Luego calcula el total semanal y
# clasifica la jornada.
# ---------------------------------------------------------

UMBRAL_HORAS = 40
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def solicitar_hora(mensaje):
    """
    Solicita una hora válida al usuario.
    Solo permite números enteros mayores o iguales a 0.
    """
    while True:
        try:
            hora = int(input(mensaje))
            if hora >= 0:
                return hora
            else:
                print("Error: la hora no puede ser negativa.")
        except ValueError:
            print("Error: ingrese un número entero válido.")


def crear_matriz():
    """
    Crea la matriz con 4 recursos.
    Cada fila tendrá la estructura:
    [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    """
    matriz = []

    for i in range(4):
        print(f"\nIngrese los datos del recurso {i + 1}:")
        nombre = input("Nombre del recurso: ")

        fila = [nombre]

        for dia in DIAS:
            hora = solicitar_hora(f"Horas trabajadas el {dia}: ")
            fila.append(hora)

        matriz.append(fila)

    return matriz


def calcular_total_y_clasificacion(recurso):
    """
    Recibe una fila de la matriz y retorna:
    nombre, total de horas y clasificación
    """
    nombre = recurso[0]
    horas = recurso[1:]
    total_horas = sum(horas)

    if total_horas > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar o inferior"

    return nombre, total_horas, clasificacion


def mostrar_reporte(matriz):
    """
    Recorre la matriz y muestra el reporte final.
    """
    print("\n" + "=" * 60)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS")
    print("=" * 60)
    print(f"{'Recurso':<20}{'Total Horas':<15}{'Clasificación'}")
    print("-" * 60)

    for recurso in matriz:
        nombre, total_horas, clasificacion = calcular_total_y_clasificacion(recurso)
        print(f"{nombre:<20}{total_horas:<15}{clasificacion}")


def main():
    matriz_horas = crear_matriz()
    mostrar_reporte(matriz_horas)


main()