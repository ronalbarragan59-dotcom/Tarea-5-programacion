# horas trabajadas de cada persona
trabajadores = [
    ["Carlos", 8, 9, 8, 8, 9],
    ["Ana", 7, 8, 8, 8, 7],
    ["Luis", 10, 9, 9, 8, 8],
    ["Maria", 8, 8, 8, 8, 8]
]

# funcion para calcular horas
def horas(persona):

    nombre = persona[0]

    total = persona[1] + persona[2] + persona[3] + persona[4] + persona[5]

    if total > 40:
        estado = "Sobretiempo"
    else:
        estado = "Horario normal"

    print("Nombre:", nombre)
    print("Total:", total)
    print("Estado:", estado)
    print("----------------")


for x in trabajadores:
    horas(x)