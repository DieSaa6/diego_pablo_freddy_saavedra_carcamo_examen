# Sistema de gestión de la ferretería TecnoTools
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    try:
        opcion = int(input("Ingrese opción: "))
        if 1 <= opcion <= 6:
            return opcion
        print("Debe seleccionar una opción válida")
    except ValueError:
        print("Debe seleccionar una opción válida")
    return 0


def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False


def unidades_categoria(herramientas, bodega, categoria):
    total = 0
    for codigo in herramientas:
        if herramientas[codigo][1].lower() == categoria.lower():
            total += bodega[codigo][1]
    print("El total de unidades disponibles es:", total)


def busqueda_precio(herramientas, bodega, p_min, p_max):
    resultado = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if p_min <= precio <= p_max and unidades != 0:
            resultado.append(herramientas[codigo][0] + "--" + codigo)
    resultado.sort()
    if len(resultado) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        print("Las herramientas encontradas son:", resultado)


def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    return False


def validar_texto(dato):
    return dato.strip() != ""


def validar_codigo(codigo):
    return validar_texto(codigo)


def validar_nombre(nombre):
    return validar_texto(nombre)


def validar_categoria(categoria):
    return validar_texto(categoria)


def validar_subcategoria(subcategoria):
    return validar_texto(subcategoria)


def validar_marca(marca):
    return validar_texto(marca)


def validar_pais_origen(pais_origen):
    return validar_texto(pais_origen)


def validar_es_electrica(es_electrica):
    return es_electrica.lower() == "s" or es_electrica.lower() == "n"


def validar_precio(precio):
    return precio > 0


def validar_unidades(unidades):
    return unidades >= 0


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    if buscar_codigo(herramientas, codigo):
        return False
    herramientas[codigo] = [nombre, categoria, subcategoria, marca, pais_origen, es_electrica]
    bodega[codigo] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    return False


# ---------- Programa principal ----------
herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
}
bodega = {
    'H001': [89990, 8],
    'H002': [12990, 15],
    'H003': [149990, 3],
    'H004': [199990, 0],
    'H005': [34990, 6],
    'H006': [79990, 4]
}

opcion = 0
while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("Ingrese categoría a consultar: ")
        unidades_categoria(herramientas, bodega, categoria)

    elif opcion == 2:
        valido = False
        while not valido:
            try:
                pMin = int(input("Ingrese precio mínimo: "))
                pMax = int(input("Ingrese precio máximo: "))
                if pMin >= 0 and pMin <= pMax:
                    valido = True
                    busqueda_precio(herramientas, bodega, pMin, pMax)
                else:
                    print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
            except ValueError:
                print("Debe ingresar valores enteros")

    elif opcion == 3:
        continuar = "s"
        while continuar == "s":
            codigo = input("Ingrese código de la herramienta: ").upper()
            nuevoPrecio = 0
            while nuevoPrecio <= 0:
                try:
                    nuevoPrecio = int(input("Ingrese nuevo precio: "))
                    if nuevoPrecio <= 0:
                        print("El precio debe ser mayor que cero")
                except ValueError:
                    print("Debe ingresar valores enteros")
            if actualizar_precio(bodega, codigo, nuevoPrecio):
                print("Precio actualizado")
            else:
                print("El código no existe")
            continuar = input("¿Desea actualizar otro precio (s/n)?: ").lower()
            while continuar != "s" and continuar != "n":
                continuar = input("¿Desea actualizar otro precio (s/n)?: ").lower()

    elif opcion == 4:
        codigo = input("Ingrese código de la herramienta: ").upper()
        nombre = input("Ingrese nombre: ")
        categoria = input("Ingrese categoría: ")
        subcategoria = input("Ingrese subcategoría: ")
        marca = input("Ingrese marca: ")
        paisOrigen = input("Ingrese país de origen: ")
        esElectricaTexto = input("¿Es eléctrica? (s/n): ")
        try:
            precio = int(input("Ingrese precio: "))
            unidades = int(input("Ingrese unidades: "))
            if not validar_codigo(codigo):
                print("El código no puede estar vacío")
            elif not validar_nombre(nombre):
                print("El nombre no puede estar vacío")
            elif not validar_categoria(categoria):
                print("La categoría no puede estar vacía")
            elif not validar_subcategoria(subcategoria):
                print("La subcategoría no puede estar vacía")
            elif not validar_marca(marca):
                print("La marca no puede estar vacía")
            elif not validar_pais_origen(paisOrigen):
                print("El país de origen no puede estar vacío")
            elif not validar_es_electrica(esElectricaTexto):
                print("Debe ingresar 's' o 'n'")
            elif not validar_precio(precio):
                print("El precio debe ser un entero mayor que cero")
            elif not validar_unidades(unidades):
                print("Las unidades deben ser un entero mayor o igual a cero")
            else:
                esElectrica = esElectricaTexto.lower() == "s"
                if agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, paisOrigen, esElectrica, precio, unidades):
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")
        except ValueError:
            print("Debe ingresar valores enteros")

    elif opcion == 5:
        codigo = input("Ingrese código de la herramienta: ").upper()
        if eliminar_herramienta(herramientas, bodega, codigo):
            print("Herramienta eliminada")
        else:
            print("El código no existe")

print("Programa finalizado.")