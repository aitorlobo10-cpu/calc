
while True:
    print("=== calculadora infinita ===")
    print("1. sumar")
    print("2. restar")
    print("3. multiplicar")
    print("4. dividir")
    print("5. salir")
    opcion = int(input("elije una opcion 1-5: "))
    print(" la opcion es:", opcion)
    if opcion == 5:
        print(" gracias por usar esta increible calculadora  ")
        break 
if opcion == 1:
    if opcion == 1:
          print(" entro en el if")
    NUMERO1 = int(input("Introducir el primer número: "))
    NUMERO2 = int(input("Introduce el segundo número: "))
    print("Resultado:", NUMERO1 + NUMERO2)
elif opcion == 2:
        NUMERO1 = int(input("Introducir el primer número: "))
        NUMERO2 = int(input("Introduce el segundo número: "))
        print("Resultado:", NUMERO1 - NUMERO2)
elif opcion == 3:
        NUMERO1 = int(input("Introducir el primer número: "))
        NUMERO2 = int(input("Introduce el segundo número: "))
        print("Resultado:", NUMERO1 * NUMERO2)
elif opcion == 4:
        NUMERO1 = int(input("Introducir el primer número: "))
        NUMERO2 = int(input("Introduce el segundo número: "))
        if NUMERO2 != 0:
            print("Resultado:", NUMERO1 / NUMERO2)
        else:
            print("Error.")