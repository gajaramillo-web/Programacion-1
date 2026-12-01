# Simulacion de puertos
puertos= [22,80,443,21,3389,8080]
#Recorrer toda la lista de puertos
print("******Lista de puertos******")
for puerto in puertos: 
    print("Revisando puerto", puerto)
print("******Clasificar puertos******")

for puerto in puertos:
    if puerto ==22:
        print(puerto, "-> SSH")
    elif puerto ==80 or puerto ==8080:
        print(puerto, "-> HTTP")
    elif puerto ==443:
        print(puerto, "-> HTTPS")
    elif puerto <1024:
        print(puerto, "-> reservado")
    else: 
        print(puerto, "-> otro puerto")

# Los puertos menores que 1024 sin puertos reservados: los usan servicios conocidos
# del sistema.

#print("*******Puertos reservados******")

#for puerto in puertos:
    #if puerto < 1024:
       # print(puerto, "-> puerto reservado para servicio del sistema")
   # else:
    #    print(puerto, "-> puertos no reservado")

print("*******Alerta de puertos******")

reservados= 0

for puerto in puertos:
    if puerto ==21 or puertos ==23:
        print("ALERTA: puertos inseguro", puerto)
        break
    if puerto <1024:
        #reservaodos= reservado+1
        reservados +=1 
    if puerto ==22:
            print(puerto, "->SSH")
    elif puerto ==80 or puerto ==8080:
            print(puerto, "->HTTP")
    elif puerto ==443:
        print (puerto, "->HTTPS")
    elif puerto < 1024:
        print(puerto, "-> Reservado")
    else:
        print(puerto, "-> No comun")
else:
    print("Revision completa: sin puertos inseguros")
print("Puertos reservados:", reservados)

###Sgdgdfg