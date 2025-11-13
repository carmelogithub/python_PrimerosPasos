#https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator
def numeros():
    # Sumar dos números
    print(2+3)
    #Resta y multiplicación
    print(50-5*6)#precedencia de operadores
    print(50-(5*6))#uso de paréntesis
    #5+8/2 divide primero y luego suma
    print(5+8/2) #9.0 tipo de dato float
    # / devuelve un float
    # // devuelve un entero
    # % devuelve el resto de la división
    print(17/3)  #5.666666666666667
    print(17//3) #5 
    print(17%3)  #2
    # Elevar a una potencia **
    print(5**2) #25
    #asignación de variables
    ancho=20
    alto=6
    print(ancho*alto) #120
    #dato generaría un error porque no está definido
    print(5+6.3*2) # 17.6   
#numeros()#llama a la función números

def texto():
    print('texto con comillas simples')
    print("texto con comillas dobles")
    print("El disco en windows está en C:\ y mi correo es carmelo@gmail.com")
    print("una línea\notra línea")
    print(r"la ruta es C:\nueva") #cadena raw no interpreta caracteres especiales
    palabra="Python"
    print(palabra*5) #repite la cadena 5 veces
    print(palabra+" es un lenguaje de programación")#concatena cadenas
    print(palabra[2]) #imprime la letra en la posición 2 (tres es el índice)
#llamar a la función texto
#texto()

def listas():
    #crear listas
    numeros=[3, 5, 7, 9, 11]
    ciudades=["Madrid", "Barcelona", "Valencia", "Sevilla"]
    print(ciudades[1])
    ciudades.append("Bilbao") #añade un elemento al final de la lista
    print(ciudades)
    numeros.pop()
    print(numeros)
#llamar a la función listas
#listas()

def bucles():
    a,b=2,5 #asignación múltiple de variables
    while a<10:  #condición
        print(a)
        a+=1 #incrementa a en 1 
bucles()#llama a la función bucles
    
    