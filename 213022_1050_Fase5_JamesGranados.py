# Nombre del estudiante: James Ricardo Granados Tellez
# Grupo: 213022_1050
# Programa: Ingeniería de Telecomunicaciones
# Código Fuente: autoría propia



# Constantes
LIMITE_HORAS = 40
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

# Matriz creada desde el inicio: 4 filas con [nombre, lun, mar, mie, jue, vie]
horas_equipo = [
    ["", 0, 0, 0, 0, 0],
    ["", 0, 0, 0, 0, 0],
    ["", 0, 0, 0, 0, 0],
    ["", 0, 0, 0, 0, 0],
]


def leer_horas(dia):
    """
    Pide las horas de un día. Repite la pregunta mientras el valor no sea
    un número entero entre 0 y 24.
    """
    texto = input("  Horas trabajadas el " + dia + ": ").strip()
    while not texto.isdigit() or int(texto) > 24:
        print("  Error: ingrese un número entero entre 0 y 24.")
        texto = input("  Horas trabajadas el " + dia + ": ").strip()
    return int(texto)


def calcular_jornada(fila):
    """
    Recibe una fila de la matriz [nombre, lun, mar, mie, jue, vie]
    y retorna el total de horas semanales y la clasificación de la jornada.
    """
    total = 0
    for i in range(1, 6):
        total = total + fila[i]

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print()
    print("=" * 60)
    print("INFORME DE HORAS SEMANALES")
    print("=" * 60)
    print(f"{'Recurso':<12}{'Total horas':<15}{'Clasificación'}")
    print("-" * 60)

    for fila in matriz:
        nombre = fila[0]
        total, clasificacion = calcular_jornada(fila)
        print(f"{nombre:<12}{total:<15}{clasificacion}")

    print("=" * 60)


# Programa principal: se llena la matriz por posición (fila i, columna j)
for i in range(4):
    print("\nRecurso", i + 1, "de 4")
    horas_equipo[i][0] = input("  Nombre del recurso: ")

    for j in range(1, 6):
        horas_equipo[i][j] = leer_horas(DIAS[j - 1])

mostrar_informe(horas_equipo)