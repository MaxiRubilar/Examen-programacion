#Diccionarios videojuegos
juegos = {'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,
    'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,
    'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True,
    'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,
    'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,
    'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,
    'IronGate']}
#Inventario de cantidad de videojuegos
inventario = {'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]}

#Elegir opcion de menu
from logica import opcion
while True:
    if opcion >= 1 and <= 6:
        print(f"la opcion {opcion} esta dentro del rango de opciones")
    else: opcion = ValueError
    print("Su opcion no esta disponible")

#Opcion 1
    from logica import nombre_plataforma
    if opcion == 1:
        codigos =+ 1
        for plataforma in juegos:
            if plataforma == 'PC' or 'PS5' or 'Switch' or 'Xbox':
                disponible = (juegos[1]) and print(inventario[2])
                print(f"Los juegos que se han encontrado son {disponible}")
            else: "" in plataforma and not plataforma.strip()
            print("Su opcion es incorrecta, por favor corrigalo")

#Opcion 2
        from logica import precio_mayor and precio_menor
    elif opcion == 2:
        for juego in inventario:
            if juego >= p_max and <= p_min:
                print("Juego con precio correcto")
            elif inventario[2] not in 0:
                print("El juego si tiene stoc disponible")
            elif juego and inventario[2] == True:
                print(juegos[1, [2]])
            else:
                print("Por favor ingrese un valor correcto")

#Opcion 3
    elif opcion == 3:
        from logica import buscar_codigo and actualizar_precio
        buscar_codigo == True
        for codigos in inventario:
            if codigo == True and actualizar_precio not in inventario[1]
                print(f"el juego con el codigo {codigo} ha sido actualizado su precio a {actualizar_precio}")
            else:
                print("el codigo no existe")

#Opcion 4
    elif opcion == 4:
        from logica import agregar_juego
        if agregar_juego not in juegos
            print("Su nuevo juego ha sido ingresado")
        else:
            print("El juego escrito sigue disponible")

#Opcion 5
    elif opcion == 5:
        from logica import eliminar_juego
        for cantidad_juegos in juegos:
            if eliminar in juegos:
                juegos.remove(2)
                print("Juego eliminado")
            else eliminar not in juegos:
                print("El juego ingresado no existe")

#Opcion 6
    elif opcion == 6:
        print("Programa finalizado")
    break

    