print("==============================")
print("      MI CALCULADORA")
print("===============================")

while True:
    print("")
    print("¿Qué operasion deseas realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. multiplicar")
    print("4.division")
    print("5.potensia")
    print("6.radicacion")
    print("7.salir")
    print("-----------------------")

    opcion = input("Elige una opsión: ")

    if opcion=="1":
        num1 = input("Ingrsa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero: ")
        num2 = int(num2)
        print("El resultado de la suma es:",num1+num2)

    elif opcion=="2": 
        num1 = input("Imgresa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero: ")
        num2 = int(num2)
        print("El resultado de la resta es:",num1-num2)
    elif opcion=="3":
        num1 = input("Imgresa el primer numero: ")  
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la multiplicasion es:",num1*num2)
    elif opcion=="4":
        num1 = input("Ingresa el primer numero: ")  
        num1 = int(num1)  
        num2 = input("Imgresa el primer numero")  
        num2 = input(num2)  

