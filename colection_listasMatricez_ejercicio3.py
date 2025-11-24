#ejercicio 3

n = int(input("Ingrese el tamaño de la matiz: "))      #solicita el tamaño de la matriz

identidad = []                                         #crea lista identidad vacia
for i in range(n):                                     #recorre rango n
    fila = []                                          #crea lista fila vacia
    for j in range(n):                                 #recorre rango n
        if i == j:                                     #si i es igual a j
            fila.append(1)                             #agrega 1 a fila
        else:                                          #sino
            fila.append(0)                             #agrega 0 a fila
    identidad.append(fila)                             #agrega fila a identidad
    
print ("Matriz identidad:", identidad)                 #imprime mensaje