#Ejercicio 1: convertir un texto en numero sin que el programs se caiga 

#texto_ingresado= input("Escribe tu numero preferido:")

#try:
    #numero_favorito= int(texto_ingresado)
   # print("Tu numero favorito multiplicado por 2 es:", numero_favorito*2)
#except ValueError:
    #print("Esto no es un numero entero. Ejemplo 7")

# Ejercicio 2

# try:
#     total_cuenta=float(input("Total de cuenta en dolares:"))
#     numero_amigos=int(input("Entre cuantas personas se divide la cuenta"))
#     pago_por_persona=total_cuenta/numero_amigos
#     print("Cada persona paga:",round(pago_por_persona,2) , "dolares")
# except ValueError:
#     print("Error escribe solo numeros(usa punto para decimales)")
# except ZeroDivisionError:
#     print("Error: no se puede dividir la cuneta en tre 0 personas")
    

# Registro de notas
try:
    nota_estudiante= float(input("Ingrese la nota del estudiante(0 a 10):"))
except ValueError as detalle_error:
    print("La nota debe ser un numero")
    print("Detalle tecnico:", detalle_error)
else:
    if nota_estudiante <0 or nota_estudiante >10:
        print("La nota debe estar entre entre 0 y 10")
    elif nota_estudiante >=7:
        print("Nota registrada:", nota_estudiante, "- APROBADO")
    else:
        print("Nota registrada:", nota_estudiante, "- REPROBADO")
finally:
    print("Fin del registro")