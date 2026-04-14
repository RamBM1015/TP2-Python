ef mostrar_menu():

    print("\n--- 🚀 SISTEMA DE CONTROL LUNAR ---")
    print("1. Playlist Dinámica (listas)")
    print("2. Promedio de Calificaciones")   
    print("3. Inventario de Productos")
    print("4. Coordenadas (tuplas)")
    print("5. Invitados Únicos (sets)")
    print("6. Salir")


def ejecutar_asistente():
    continuar = True

    while continuar:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-6): ")


#Opcion 1 playlist


        if opcion == "1":
            playlist = []

            cantidad = int(input("¿Cuántas canciones desea agregar?: "))

            for i in range(cantidad):
                cancion = input(f"Canción {i+1}: ")
                playlist.append(cancion)

            playlist.sort()

            print("\n🎵 Playlist:")
            for c in playlist:
                print("-", c)


#Opcion 2 promedio


        elif opcion == "2":
            print("\n Cálculo de promedio")

            notas = []

            cantidad = int(input("¿Cuántas notas?: "))

            for i in range(cantidad):
                nota = float(input(f"Nota {i+1}: "))
                notas.append(nota)

            promedio = sum(notas) / len(notas)

            print("Notas:", notas)
            print("Promedio:", promedio)


#Opcion 3 inventario


        elif opcion == "3":
            print("\n📦 Inventario")

            inventario = []

            cantidad = int(input("¿Cuántos productos?: "))

            for i in range(cantidad):
                id_p = input("ID: ")
                desc = input("Descripción: ")
                precio = float(input("Precio: "))

                inventario.append((id_p, desc, precio))

            total = 0

            for id_p, desc, precio in inventario:
                print(id_p, desc, precio)
                total += precio

            print("Total:", total)


#opcion 4 coordenadas


        elif opcion == "4":
            print("\n📍 Coordenadas")

            x = float(input("Ingrese X: "))
            y = float(input("Ingrese Y: "))

            coordenada = (x, y)

            print("Coordenada:", coordenada)

            try:
                coordenada[0] = 100
            except TypeError:
                print("⚠️ No se puede modificar (tupla)")

            print("X:", coordenada[0])
            print("Y:", coordenada[1])


#opcion 5 invitados unicos


        elif opcion == "5":
            print("\n🎉 Invitados únicos")

            invitados = set()

            while True:
                nombre = input("Nombre (o 'fin'): ")

                if nombre.lower() == "fin":
                    break

                invitados.add(nombre)

            print("\nLista:")
            for inv in invitados:
                print("-", inv)

            print("Total:", len(invitados))

            buscar = input("Buscar nombre: ")

            if buscar in invitados:
                print("Está en la lista")
            else:
                print("No está en la lista")

        elif opcion == "6":
            print("Saliendo...")
            continuar = False

        else:
            print("Opción inválida")


if __name__ == "__main__":
    ejecutar_asistente()
