        else:
            print("Seguí practicando")


def ver_intentos():
    cursor.execute("SELECT id, jugador, puntos FROM intentos")
    datos = cursor.fetchall()

    print("\n--- Todos los intentos ---")
    if len(datos) == 0:
        print("No hay intentos guardados.")
    else:
        for intento in datos:
            print("ID:", intento[0], "Jugador:", intento[1], "Puntos:", intento[2])


def ver_total():
    cursor.execute("SELECT COUNT(*) FROM intentos")
    total = cursor.fetchone()[0]
    print("Cantidad total de intentos:", total)


# Menú principal
opcion = ""

while opcion != "4":
    print("\n--- FERIA ESCOLAR ---")
    print("1. Registrar un intento")
    print("2. Ver todos los intentos")
    print("3. Consultar el total de intentos")
    print("4. Salir")

    opcion = input("Elegí una opción: ")

    if opcion == "1":
        registrar_intento()
    elif opcion == "2":
        ver_intentos()
    elif opcion == "3":
        ver_total()
    elif opcion == "4":
        print("Programa finalizado.")
    else:
        print("Esa opción no existe. Probá de nuevo.")

# Cierro la conexión con la base de datos.
conexion.close()

# Comprobé que los datos quedan guardados cerrando el programa y abriéndolo
# otra vez. Al consultar el listado y el total, los intentos seguían apareciendo.
