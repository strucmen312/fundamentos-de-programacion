# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Grupo: 213022_799
# Fase 5 - Evaluación Final POA - Problema 5
# Estudiante: Mateo Andrés Bermeo Cortés
# Programa: Ingeniería de Sistemas
# CEAD: Pitalito
# Tutora: Yenny Carolina Rodriguez Vargas
# Código Fuente: Autoría propia
# ==============================================================================

def calcular_horas_semanales(registro_recurso):
    """
    Recibe una fila de la matriz con el formato:
    [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    Retorna la suma total de las horas trabajadas de lunes a viernes.
    """
    total_horas = 0
    # Se recorre desde el índice 1 hasta el final para omitir el nombre (índice 0)
    for i in range(1, len(registro_recurso)):
        total_horas = total_horas + registro_recurso[i]
    return total_horas


def clasificar_jornada(total_horas):
    """
    Evalúa el total de horas semanales y retorna la clasificación:
    - 'Sobretiempo' si es mayor a 40 horas.
    - 'Horario estándar' si es menor o igual a 40 horas.
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def generar_reporte(matriz_horas):
    """
    Recorre la matriz completa, procesa cada recurso usando las funciones
    modulares e imprime el informe final en consola.
    """
    print("=" * 65)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS Y CLASIFICACIÓN DE JORNADA")
    print("=" * 65)
    print(f"{'Recurso':<20} | {'Total Horas':<15} | {'Clasificación'}")
    print("-" * 65)

    for fila in matriz_horas:
        nombre = fila[0]
        total = calcular_horas_semanales(fila)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<20} | {total:<15} | {clasificacion}")

    print("=" * 65)


def main():
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_equipo = [
        ["Julian Andres", 9, 8, 9, 8, 8],     # Total: 42 -> Sobretiempo
        ["Susana Maria", 8, 8, 8, 8, 8],      # Total: 40 -> Horario estándar
        ["Mateo", 7, 8, 7, 8, 6],             # Total: 36 -> Horario estándar
        ["jose Holmer", 9, 9, 8, 9, 8]        # Total: 43 -> Sobretiempo
    ]

    generar_reporte(matriz_equipo)


# Punto de entrada del programa
if __name__ == "__main__":
    main()