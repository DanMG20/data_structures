"""
Ejemplo de una busqueda lineal en un array ordenado

Sea 
array = [1,2,3,4,5,6,8,9,10]

"""



def linear_search(valor,array): 
    for indice in range (len(array)):
        # Si el valor del array es igual al buscado retorna su posicion
        if valor == array[indice]: 
            return indice
        elif array[indice] > valor:
            return None
    return None 
array = [1,2,3,4,5,6,8,9,10]
valor = 2
print(linear_search(valor,array))