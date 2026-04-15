# Ejercicio 1— “Caja del Kiosco”

nombre = input("Ingrese nombre de cliente (solo letras): ")
total_sin = 0
total_con = 0
ahorro = 0
listado_total_productos = ""
productos_sin = 0

while nombre.isalpha() != True or nombre == " ":
    print("Error: El nombre debe contener solo letras.")
    nombre = input("Ingrese nombre de cliente: ")

cantidad_productos = input("Ingresar cantidad de productos: ")
while not cantidad_productos.isdigit() or int(cantidad_productos) == 0:
    print("Error: Solo se admiten numeros enteros positivos.")
    cantidad_productos = input("Ingresar cantidad de productos: ")

for cantidad in range(1, int(cantidad_productos)+1):
    precio = input(f"Precio del producto {cantidad}: ")
    while not precio.isdigit():
        print("Error: Solo se admiten numeros.")
        precio = input(f"Precio del producto {cantidad}: ")

    descuento = input("Tiene descuento? (s/n): ").lower()
    while descuento != "n" and descuento != "s":
        print("Error: Usar solo letras 's' o 'N'")
        descuento = input("Tiene descuento? (s/n): ").lower()

    precio = int(precio)
    total_sin += precio
    if descuento == "s":
        total_con += precio * 0.9
        ahorro += precio * 0.1
    else:
        productos_sin += precio
    listado_total_productos += (f"Producto {cantidad} - Precio: {precio} Descuento (S/N): {descuento} \n")


promedio = float(total_sin) / float(cantidad_productos)
total_con_y_sin = total_con + productos_sin
print(f"Cliente: {nombre}")
print(f"Cantidad de prductos: {cantidad_productos}")
print(listado_total_productos)
print(f"Total sin descuentos: ${total_sin}")
print(f"Total con descuentos: ${total_con_y_sin}")
print(f"Ahorro: ${ahorro}")
print(f"Promedio por producto: ${promedio:.2f}")


# Ejercicio 2 — “Acceso al Campus y Menú Seguro”

USUARIO_CORRECTO = "alumno"
clave_correcta = "python123"
opcion = "0"

for n in range(3, 0, -1):
    usuario = input("Ingrese nombre de usuario: ")
    contraseña = input("Ingrese contraseña: ")
    if usuario == USUARIO_CORRECTO and contraseña == clave_correcta:
        print("Acceso concedido.")
        while opcion != "4":
            print("Menu de opciones")
            print("1. Ver estado de inscripción\n2. Cambiar clave\n3. Mostrar mensaje motivacional\n4. Salir")
            opcion = input("Elija una opcion del menu: ")
            validacion_1 = opcion.isdigit()
            validacion_2 = opcion in ("1","2","3","4")
            if validacion_1 == False:
                print("Error: ingrese un número válido.")
                opcion = input("Opcion del menu: ")
            elif validacion_2 == False:
                print("Error: opción fuera de rango.")
            else:
                if opcion == "1":
                    print("1: estado de inscripción")
                    print("Inscripto")
                    print("///////////")
                elif opcion == "2":
                    print("2: Cambiar clave")
                    nueva_clave = input("Igresar clave nueva: ")
                    confirmacion =input("Confirmar clave nueva: ")
                    while nueva_clave != confirmacion or len(nueva_clave) < 6:
                        if nueva_clave != confirmacion:
                            print("Error: Deven coincidir")
                            nueva_clave = input("Igresar clave nueva: ")
                            confirmacion =input("Confirmar clave nueva: ")
                        else:
                            print("Error: Minimo 6 caracteres")
                            nueva_clave = input("Igresar clave nueva: ")
                            confirmacion =input("Confirmar clave nueva: ")
                    print("Clave Actualizada")
                    print("///////////")
                    clave_correcta = nueva_clave
                elif opcion == "3":
                    print("3. Mensaje motivacional")
                    print("Vive\nRíe\nAma")
                    print("///////////")
                else:
                    print("4. Volver al login")
                    print("///////////")
        opcion = "0"
    else:
        print(f"Error: credenciales inválidas, quedan {n-1} intentos")
print("Cuenta bloqueada")

# Ejercicio 5 — “Escape Room:"La Arena del Gladiador"

vida_del_gladiador = 100
vida_del_enemigo = 100
pociones_de_vida = 3
daño_base = 15         #"Ataque Pesado"
daño_base_del_enemigo = 12
turno_gladiador = True

print("---BIENVENIDO A LA ARENA---")
nombre_gladiador = input("Nombre del Gladiador: ").strip()
while not nombre_gladiador.isalpha():
    print("Cuidado! Solo debe contener letras el nombre.")
    nombre_gladiador = input("Nombre del Gladiador: ").strip()
print("=== INICIO DEL COMBATE===")
while vida_del_gladiador > 0 and vida_del_enemigo > 0:
    print(f"Puntos de vida: {vida_del_gladiador}HP")
    print(f"Oponente: {vida_del_enemigo}HP")
    print(f"Pociones disponibles: {pociones_de_vida}")
    
    print("Elija una opcion: ")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar (+30HP)")
    accion = input("Seleccionar opcion (1, 2 o 3): ")
    while not accion.isdigit() or accion not in ("1", "2", "3"):
        print("Error: Debe ingresar 1, 2 o 3")
        accion = input("Seleccionar opcion (1, 2 o 3): ")
    if accion == "1":
        print("Ataque Pesado")
        if vida_del_enemigo < 20:
            print("Golpe Critico!")
            ataque = float(daño_base * 1.5)
            vida_del_enemigo -= ataque
            print(f"¡Atacaste al enemigo por {ataque} puntos de daño!")
        else:
            print(f"Golpeas al contrario causando {daño_base} puntos de daño.")
            vida_del_enemigo -= daño_base
    elif accion == "2":
        print("Ráfaga Veloz")
        for i in range(3):
            vida_del_enemigo -= 5
            print(" > Golpe conectado por 5 de daño")
    else:
        print("Curar")
        print("Rebuscas agilmente en tu inventario una pocion de curacion")
        if pociones_de_vida > 0:
            print("Bebes la pocion: +30HP")
            vida_del_gladiador += 30
            pociones_de_vida -= 1
        else:
            print("¡No quedan pociones!")

    print("El oponente contraataca!")
    vida_del_gladiador -= daño_base_del_enemigo
    print(f"¡Ataque enemigo: -{daño_base_del_enemigo}HP!")


    print("===NUEVO TURNO===")

if vida_del_gladiador > 0:
    print(f"¡VICTORIA! {nombre_gladiador} has ganado la batalla!")
else:
    print("DERROTA. Has caído en combate.")