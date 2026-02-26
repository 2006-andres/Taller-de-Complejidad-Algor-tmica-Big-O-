#RETO A

def interseccion_ingenua(lista1, lista2):
    # Lista donde se guardarán los elementos comunes
    comunes = []

    # Recorre cada elemento de la primera lista
    for elem1 in lista1:
        # Por cada elemento de lista1, recorre toda la lista2
        for elem2 in lista2:
            # Si los elementos son iguales y aún no están en la lista de comunes
            if elem1 == elem2 and elem1 not in comunes:
                comunes.append(elem1)

    # Devuelve la lista con los elementos en común
    return comunes

#RETO B

def interseccion_set(lista1, lista2):
    # Convertimos la segunda lista en un conjunto (set)
    # La búsqueda en un set es O(1)
    set2 = set(lista2)

    comunes = []

    # Recorremos la primera lista una sola vez
    for elem in lista1:
        # Verificamos si el elemento está en el set
        if elem in set2:
            comunes.append(elem)

    # Devuelve la lista con los elementos comunes
    return comunes