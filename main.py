def ejercicio1():
    asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
    print("Asignaturas:", asignaturas)


def ejercicio2():
    asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
    for materia in asignaturas:
        print(f"Yo estudio {materia}")


def ejercicio3():
    asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
    notas = []
    for materia in asignaturas:
        nota = input(f"¿Qué nota sacaste en {materia}? ")
        notas.append(nota)

    for i in range(len(asignaturas)):
        print(f"En {asignaturas[i]} has sacado {notas[i]}")


def ejercicio4():
    numeros = input("Introduce los números ganadores separados por comas: ")
    lista = [int(n) for n in numeros.split(",")]
    lista.sort()
    print("Números ordenados:", lista)


def ejercicio5():
    numeros = list(range(1, 11))
    numeros.reverse()
    print("Números del 10 al 1:", ", ".join(map(str, numeros)))


def ejercicio6():
    asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
    reprobadas = []

    for materia in asignaturas:
        nota = float(input(f"Nota de {materia}: "))
        if nota < 70:   # Puedes cambiar el criterio si es de 1-10
            reprobadas.append(materia)

    print("Tienes que repetir:", reprobadas)


def ejercicio7():
    abecedario = [chr(i) for i in range(97, 123)]  # letras a-z
    resultado = [letra for idx, letra in enumerate(abecedario, start=1) if idx % 3 != 0]
    print("Abecedario sin múltiplos de 3:", resultado)


def ejercicio8():
    palabra = input("Introduce una palabra: ")
    if palabra.lower() == palabra.lower()[::-1]:
        print("Es un palíndromo.")
    else:
        print("No es un palíndromo.")


def ejercicio9():
    palabra = input("Introduce una palabra: ").lower()
    vocales = "aeiou"
    contador = {v: palabra.count(v) for v in vocales}
    print("Cantidad por vocal:", contador)


def ejercicio10():
    precios = [50, 75, 46, 22, 80, 65, 8]
    print("Precio menor:", min(precios))
    print("Precio mayor:", max(precios))


def ejercicio11():
    v1 = [1, 2, 3]
    v2 = [-1, 0, 2]
    producto = sum(a * b for a, b in zip(v1, v2))
    print("Producto escalar:", producto)


def ejercicio12():
    import math
    numeros = input("Introduce números separados por comas: ")
    lista = [float(n) for n in numeros.split(",")]

    media = sum(lista) / len(lista)
    varianza = sum((x - media) ** 2 for x in lista) / len(lista)
    desviacion = math.sqrt(varianza)

    print(f"Media: {media}")
    print(f"Desviación típica: {desviacion}")


# ===========================
#        MENÚ PRINCIPAL
# ===========================
def menu():
    while True:
        print("\n=== MENÚ DE EJERCICIOS ===")
        print("1. Ejercicio 1")
        print("2. Ejercicio 2")
        print("3. Ejercicio 3")
        print("4. Ejercicio 4")
        print("5. Ejercicio 5")
        print("6. Ejercicio 6")
        print("7. Ejercicio 7")
        print("8. Ejercicio 8")
        print("9. Ejercicio 9")
        print("10. Ejercicio 10")
        print("11. Ejercicio 11")
        print("12. Ejercicio 12")
        print("0. Salir")

        opcion = input("Selecciona una opción: ")

        funciones = {
            "1": ejercicio1,
            "2": ejercicio2,
            "3": ejercicio3,
            "4": ejercicio4,
            "5": ejercicio5,
            "6": ejercicio6,
            "7": ejercicio7,
            "8": ejercicio8,
            "9": ejercicio9,
            "10": ejercicio10,
            "11": ejercicio11,
            "12": ejercicio12
        }

        if opcion == "0":
            print("Saliendo...")
            break
        elif opcion in funciones:
            print("")  # Línea en blanco
            funciones[opcion]()
        else:
            print("Opción inválida. Intenta de nuevo.")


# ===========================
#      EJECUTAR PROGRAMA
# ===========================
if __name__ == "__main__":
    menu()
