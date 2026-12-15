#Pedir la edad hasta que sea válida
while True:
    try:
        edad_usuario= int(input("Cuantos años tienes?"))
        if edad_usuario <0 or edad_usuario >120:
            print("Esas edad no es real. Escribe un valor entre 0 y 120")
        else:
            break #dato es correcto salgo del ciclo
    except ValueError:
        print("Escribe solo numeros enteros. Intenta otra vez")
    print("Gracias, registraste", edad_usuario , "años")