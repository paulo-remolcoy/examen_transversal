juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}


def leer_opcion():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def stock_plataforma(plataforma, juegos, inventario):
    plataforma = plataforma.strip().lower()
    total_stock = 0

    for codigo, datos in juegos.items():
        plataforma_juego = datos[1].strip().lower()
        if plataforma_juego == plataforma:
            total_stock += inventario[codigo][1]

    print(f"El total de stock disponibles es: {total_stock}")

def busqueda_precio(p_min, p_max, juegos, inventario):
    encontrados = []

    for codigo, datos in inventario.items():
        precio = datos[0]
        stock = datos[1]
        if p_min <= precio <= p_max and stock != 0:
            titulo = juegos[codigo][0]
            encontrados.append(f"{titulo}--{codigo}")

    encontrados.sort()

    if encontrados:
        print(f"Los juegos encontrados son: {encontrados}")
    else:
        print("No hay juegos en ese rango de precios.")

def buscar_codigo(codigo, inventario):
    codigo = codigo.strip().lower()
    for cod in inventario:
        if cod.lower() == codigo:
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, inventario):
    if not buscar_codigo(codigo, inventario):
        return False

    codigo = codigo.strip().lower()
    for cod in inventario:
        if cod.lower() == codigo:
            inventario[cod][0] = nuevo_precio
            return True

def validar_texto(valor):
    return valor.strip() != ""


def validar_clasificacion(valor):
    return valor in ('E', 'T', 'M')


def validar_multiplayer(valor):
    return valor in ('s', 'n')


def validar_precio(valor):
    return valor > 0


def validar_stock(valor):
    return valor >= 0


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion,
                   multiplayer, editor, precio, stock, juegos, inventario):
    if buscar_codigo(codigo, inventario):
        return False

    juegos[codigo] = [titulo, plataforma, genero, clasificacion, multiplayer, editor]
    inventario[codigo] = [precio, stock]
    return True


def eliminar_juego(codigo, juegos, inventario):
    if not buscar_codigo(codigo, inventario):
        return False

    codigo = codigo.strip().lower()
    for cod in list(inventario):
        if cod.lower() == codigo:
            del inventario[cod]
            del juegos[cod]
            return True

while True:
    opcion = leer_opcion()

    match opcion:

        case 1:
            plataforma_b = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plataforma_b, juegos, inventario)

        case 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("Debe ingresar valores enteros")
                        continue
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")

            busqueda_precio(p_min, p_max, juegos, inventario)

        case 3:
            continuar = "s"
            while continuar == "s":
                codigo = input("Ingrese código del juego: ")

                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio <= 0:
                            print("Debe ingresar un valor entero positivo")
                            continue
                        break
                    except ValueError:
                        print("Debe ingresar un valor entero positivo")

                if actualizar_precio(codigo, nuevo_precio, inventario):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        case 4:
            codigo = input("Ingrese código del juego: ")
            titulo = input("Ingrese título: ")
            plataforma = input("Ingrese plataforma: ")
            genero = input("Ingrese género: ")
            clasificacion = input("Ingrese clasificación: ")
            multiplayer_str = input("¿Es multiplayer? (s/n): ").strip().lower()
            editor = input("Ingrese editor: ")

            try:
                precio = int(input("Ingrese precio: "))
                stock = int(input("Ingrese stock: "))
            except ValueError:
                print("Debe ingresar valores enteros")
                continue

            if not validar_texto(codigo) or buscar_codigo(codigo, inventario):
                print("El código ya existe")
                continue
            if not validar_texto(titulo):
                print("El título no puede estar vacío")
                continue
            if not validar_texto(plataforma):
                print("La plataforma no puede estar vacía")
                continue
            if not validar_texto(genero):
                print("El género no puede estar vacío")
                continue
            if not validar_clasificacion(clasificacion):
                print("La clasificación debe ser 'E', 'T' o 'M'")
                continue
            if not validar_multiplayer(multiplayer_str):
                print("Debe ingresar 's' o 'n'")
                continue
            if not validar_texto(editor):
                print("El editor no puede estar vacío")
                continue
            if not validar_precio(precio):
                print("El precio debe ser mayor que cero")
                continue
            if not validar_stock(stock):
                print("El stock debe ser mayor o igual a cero")
                continue

            multiplayer = multiplayer_str == "s"

            if agregar_juego(codigo, titulo, plataforma, genero, clasificacion,
                              multiplayer, editor, precio, stock, juegos, inventario):
                print("Juego agregado")
            else:
                print("El código ya existe")

        case 5:
            codigo = input("Ingrese código del juego a eliminar: ")
            if eliminar_juego(codigo, juegos, inventario):
                print("Juego eliminado")
            else:
                print("El código no existe")

        case 6:
            print("Programa finalizado.")
            break

        case _:
            print("Debe seleccionar una opción válida")
