# Problema 5 - Control de horas
#CHRISTIAN DAVID MELO AMAYA
#GRUPO 213022
#PROGRAMA INGENERIA EN SISTEMAS
#CODIGO FUENTE: AUTORIA PROPIA#


# Función para clasificar las horas
def calcular_horas(total_horas):

    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario Estándar"


# Lista de empleados
empleados = [
    "Carlos",
    "Ana",
    "Luis",
    "Maria"
]

# Lista para guardar resultados
resultados = []

print("================================")
print("   CONTROL HORARIO PERSONAL")
print("================================")

# Menú para mostrar empleados

for i in range(len(empleados)):
    print(f"{i + 1}. {empleados[i]}")

print("--------------------------------")

# Pedir datos de cada empleado
for empleado in empleados:

    print(f"\nRegistro de horas para: {empleado}")

    lunes = int(input("Horas del lunes: "))
    martes = int(input("Horas del martes: "))
    miercoles = int(input("Horas del miércoles: "))
    jueves = int(input("Horas del jueves: "))
    viernes = int(input("Horas del viernes: "))

    # Sumar horas
    total = lunes + martes + miercoles + jueves + viernes

    # Clasificar horas
    estado = calcular_horas(total)

    # Guardar resultados
    resultados.append([empleado, total, estado])


# Mostrar reporte final
print("\n================================")
print("        REPORTE FINAL")
print("================================")

for resultado in resultados:

    nombre = resultado[0]
    total = resultado[1]
    estado = resultado[2]

    print(f"\nEmpleado: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Estado: {estado}")