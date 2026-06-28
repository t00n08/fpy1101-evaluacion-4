def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Eliminar libro")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar libros")
    print("6. Salir")
    print("====================================")

def solicitar_opcion():
    while True:
        try:
            opcion = int(input("Elija una opción: "))
            return opcion
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_copias(copias):
    return copias >= 0

def validar_prestamo(prestamo):
    return prestamo > 0

def agregar_libro(lista_libros):
    titulo = input("Ingrese el título del libro: ")
    if not validar_titulo(titulo):
        print("Error: El título no puede estar vacío ni contener solo espacios.")
        return

    try:
        copias = int(input("Ingrese la cantidad de copias: "))
    except ValueError:
        print("Error: Las copias deben ser un número entero.")
        return

    if not validar_copias(copias):
        print("Error: Las copias deben ser un número entero mayor o igual que cero.")
        return

    try:
        prestamo = int(input("Ingrese el período de préstamo (en días): "))
    except ValueError:
        print("Error: El préstamo debe ser un número entero.")
        return

    if not validar_prestamo(prestamo):
        print("Error: El período de préstamo debe ser un número entero mayor que cero.")
        return

    nuevo_libro = {
        "titulo": titulo,
        "copias": copias,
        "prestamo": prestamo,
        "disponible": False
    }
    lista_libros.append(nuevo_libro)
    print("Libro agregado exitosamente.")

def buscar_libro(lista_libros, titulo_buscar):
    for idx, libro in enumerate(lista_libros):
        if libro["titulo"] == titulo_buscar:
            return idx
    return -1

def actualizar_disponibilidad(lista_libros):
    for libro in lista_libros:
        if libro["copias"] >= 1:
            libro["disponible"] = True
        else:
            libro["disponible"] = False

def main():
    libros = []
    while True:
        mostrar_menu()
        opcion = solicitar_opcion()
        
        if opcion == 1:
            agregar_libro(libros)
        elif opcion == 2:
            titulo = input("Ingrese el título a buscar: ")
            posicion = buscar_libro(libros, titulo)
            if posicion != -1:
                libro = libros[posicion]
                print(f"Libro encontrado en la posición {posicion}:")
                print(f"  Título: {libro['titulo']}")
                print(f"  Copias: {libro['copias']}")
                print(f"  Préstamo: {libro['prestamo']}")
                estado = "DISPONIBLE" if libro["disponible"] else "SIN COPIAS"
                print(f"  Estado: {estado}")
            else:
                print("Libro no encontrado.")
        elif opcion == 3:
            titulo = input("Ingrese el título del libro a eliminar: ")
            posicion = buscar_libro(libros, titulo)
            if posicion != -1:
                libros.pop(posicion)
                print(f"El libro '{titulo}' ha sido eliminado.")
            else:
                print(f"El libro '{titulo}' no se encuentra registrado.")
        elif opcion == 4:
            actualizar_disponibilidad(libros)
            print("Disponibilidad de todos los libros actualizada.")
        elif opcion == 5:
            actualizar_disponibilidad(libros)
            print("=== LISTA DE LIBROS ===")
            for libro in libros:
                print(f"Título: {libro['titulo']}")
                print(f"Copias: {libro['copias']}")
                print(f"Préstamo: {libro['prestamo']}")
                estado = "DISPONIBLE" if libro["disponible"] else "SIN COPIAS"
                print(f"Estado: {estado}")
                print("*" * 44)
        elif opcion == 6:
            print("“Gracias por usar el sistema. Vuelva Pronto”")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

main()