
#Diccionario de videojuegos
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

while True:

    print("Menu de venta de videojuegos")
    print("1. Stock por plataforma")
    print("2. Busqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")

#Ver menu
    def leer_opcion(opcion):
        opcion = int(input("Ingrese su opcion a ver:"))
        return opcion

#dato opcion 1
    def nombre_plataforma(plataforma):
        plataforma = input("Ingrese el nombre de la plataforma a buscar: ").lower
        return plataforma

#dato opcion 2
    def precio_mayor(p_max, p_min):
        p_max = int(input("Ingrese el precio mayor"))
        p_min = int(input("Ingrese el precio memor"))
        return p_max and p_min
    
    def precio_menor(precio_me):
        precio_me = int(input("ingrese el precio menor"))
        return precio_me
    
#dato opcion 3

    def buscar_codigo(codigo):
        codigo == True
        return codigo
    
    def actualizar_precio(codigo, nuevo_precio):
        codigo = str("Ingrese su codigo: ").lower
        nuevo_precio = int(input("Ingrese nuevo precio: "))
        return codigo and nuevo_precio
    
#dato opcion 4

    def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer,
editor, precio, stock):
        return agregar_juego
    
#dato opcion 5
    def eliminar_juego(eliminar):
        eliminar = input("Ingrese el nombre del juego a eliminar: ").lower
        return eliminar
