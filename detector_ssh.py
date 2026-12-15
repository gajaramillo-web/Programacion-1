#Detecta las IP con ucho intentos de SSH fallidos 
#Limite 3 intentos podemos deducir que es un ataque

LIMITED_INTENTOS=3
intentos_por_ip={}

try:
    with open("accesos.log","r") as archivo:
        for linea in archivo:
            linea_limpia= linea.strip()
            if linea_limpia == "":
                continue
            partes= linea_limpia.split(";")
            ip=partes[0]
            servicio=partes[1]
            resultado=partes[2]

            if servicio =="ssh" and resultado== "FALLIDO":
                intentos_por_ip[ip]= intentos_por_ip.get(ip,0)+1 #Conocer la ip y detectar cuantas veces intento conectarse
except FileNotFoundError:
    print("No se encontro el archivo accesos.log")

print("Intentos ssh fallidos por IP:")
for ip,cantidad in intentos_por_ip.items():
    if cantidad >= LIMITED_INTENTOS:
        print(ip,"->",cantidad,"SOSPECHOSA")
    else:
        print(ip,"->",cantidad)
