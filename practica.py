#muestra en pantalla el cociente entero de dividir 27 entre 2
print(27//2)
#muestra en pantalla el resto de la división entre 12 y 3
print(12%3)
#muestra cuánto es 2 elevado a 8
print(2**8)

#Crea una variable llamada ciudad y guardas Madrid
ciudad="Madrid"
#Pinta la ciudad tres veces en pantalla
print(ciudad*3)
#Muestra la frase, la capital es Madrid.. concatenando la variable ciudad
print("la capital es "+ciudad)#concatenando la variable ciudad
#Muetra la letra en la posición 4 de la variable ciudad
print(ciudad[4])

#crea un grupo / lista con francia, italia, alemania y portugal
paises=["francia", "italia", "alemania", "portugal"]
#muestra en pantalla italia
print(paises[1])
#añade suiza al final de la lista
paises.append("suiza")
#elimina portugal de la lista
paises.remove("portugal")
#vuelve a pintar la lista
print(paises)
#vuelve a pintar la lista ordenada alfabéticacente  
paises.sort()
print(paises)  
 
#crea una nueva función llamada operaciones
def operaciones():
    #en esta función hay una lista con los números 10, 20, 30, 40 y 50
    numeros=[10, 20, 30, 40, 50]
    #muestra en pantalla el número 30
    print(numeros[2])
    #dale la vuelta a la lista
    numeros.reverse()
    #vuelve a pintar la lista en pantalla
    print(numeros)
    #elimina el número 40 y muestra la lista final
    numeros.remove(40)
    print(numeros)
#operaciones()

#Crear una funcion llamada numeroshasta100
#crea una variable con el valor 10
#pinta por pantalla los números desde 10 hasta 100 incluido.
#debes usar bucles... utiliza while....
def numeroshasta100():
    numero=10
    while numero<=100:
        print(numero)
        numero+=10 #incrementa en 10 Si se olvida... el bucle NO finaliza nunca. bucle infinito
numeroshasta100() ##llamar a la función 











