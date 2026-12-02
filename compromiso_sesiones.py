
# Fase 5 - Evaluación Final POA - Problema 1
# Curso: Fundamentos de Programación (213022) - UNAD

DURACION_ALTA = 180
CLICS_ALTOS = 8
DURACION_BAJA = 60
CLICS_BAJOS = 3

# Posiciones de las columnas
COL_ID = 0
COL_DURACION = 1
COL_CLICS = 2

# Matriz de sesiones
SESIONES = [
    ["C001", 250, 12],
    ["C002", 45, 10],
    ["C003", 120, 5],
    ["C004", 200, 2],
    ["C005", 180, 9],
    ["C006", 300, 8],
    ["C007", 60, 3],
]


def clasificar_compromiso(duracion, clics):
    """Clasifica el nivel de compromiso de una sesión."""

    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"

    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"

    return "Medio"


def evaluar_sesiones(matriz):
    """Recorre la matriz y construye una nueva matriz."""

    resultados = []

    for fila in matriz:
        id_cliente = fila[COL_ID]

        clasificacion = clasificar_compromiso(
            fila[COL_DURACION],
            fila[COL_CLICS]
        )

        resultados.append([id_cliente, clasificacion])

    return resultados


def mostrar_informe(resultados):
    """Imprime el informe de compromiso de sesiones."""

    print("=" * 40)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)

    print(f"{'ID del Cliente':<18}{'Compromiso':<12}")

    print("-" * 40)

    for fila in resultados:
        print(f"{fila[0]:<18}{fila[1]:<12}")

    print("-" * 40)

    print(f"Total de sesiones evaluadas: {len(resultados)}")


def main():
    """Punto de entrada del programa."""

    resultados = evaluar_sesiones(SESIONES)

    mostrar_informe(resultados)


if __name__ == "__main__":
    main()
