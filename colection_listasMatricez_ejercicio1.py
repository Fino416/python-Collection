# ejercicio 1

entreda=input("ingrese una lista de numeros separados por comas: ") #solicita entrada
entreda_lista=entreda.split(",")                                    #convierte a lista

promedio=sum(map(int, entreda_lista))/len(entreda_lista)            #calcula promedio, convierte a intmap es para convertir los elemetos en int/numeros
mayores=[list(filter(lambda x: int(x)>promedio, entreda_lista))]    #filtra numeros mayores al promedio

print("Lista original:", entreda_lista)                             #imprime lista original
print("Promedio:", promedio)                                        #imprime promedio
print("Numeros mayores al promedio:", mayores)                      #imprime numeros mayores al promedio