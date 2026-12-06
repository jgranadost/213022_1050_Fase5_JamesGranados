# Nombre del estudiante: James Ricardo Granados Tellez
# Grupo: 213022_1050
# Programa: Ingeniería de Telecomunicaciones
# Código Fuente: autoría propia

LIMITE_HORAS = 40
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

horas_equipo = [
    ["", 0, 0, 0, 0, 0],
    ["", 0, 0, 0, 0, 0],
    ["", 0, 0, 0, 0, 0],
    ["", 0, 0, 0, 0, 0],
]


def pedir_datos(matriz):
    for i in range(4):
        print("\nRecurso", i + 1, "de 4")
        matriz[i][0] = input("  Nombre del recurso: ")

        for j in range(1, 6):
            matriz[i][j] = leer_horas(DIAS[j - 1])


def leer_horas(dia):
    texto = input("  Horas trabajadas el " + dia + ": ").strip()
    while not texto.isdigit() or int(texto) > 24:
        print("  Error: ingrese un número entero entre 0 y 24.")
        texto = input("  Horas trabajadas el " + dia + ": ").strip()
    return int(texto)


def calcular_jornada(fila):
    total = 0
    for i in range(1, 6):
        total = total + fila[i]

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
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


pedir_datos(horas_equipo)
mostrar_informe(horas_equipo)