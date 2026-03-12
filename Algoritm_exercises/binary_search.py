"""
Búsqueda binaria en un array 

sea 
array = [1,2,3,4,5,6,7,8,9,10]
no funciona con los multiplos de 3 xd

"""

array = [1,2,3,4,5,6,7,8,9,10]
def binary_search(valor_buscado,array): 
    indice_inicio = 0 
    indicie_final = len(array)-1

    while indice_inicio<= indicie_final: 
        indice_medio =  (indicie_final+indice_inicio)//2
        valor_medio =  array[indice_medio]
        if valor_medio == valor_buscado: 
            return indice_medio
        elif valor_medio> valor_buscado:
            indicie_final = indice_medio -1 
            print(indicie_final)
        else:
            indice_inicio = valor_medio + 1 
    return None
        

print(binary_search(9,array))