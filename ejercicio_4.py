energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
bloqueo = 0
anti_spam = 0

agente = input("Nombre del agente: ")
while not agente.isalpha():
    print("Solo se admiten letras.")
    agente = input("Nombre del agente: ")

print(f"Sr {agente} tiene {energia} energia y {tiempo} tiempos para abrir 3 cerraduras.")
print("Si el tiempo o la energia llegan a cero perdes.")
print("Opciones: ")
print("")

while not energia <= 0 and not tiempo <= 0 and not cerraduras_abiertas == 3 and bloqueo == 0:
    print("1.FORZAR CERRADURA")
    print("costo: -20 energía, -2 tiempo")
    
    print("2.HACKEAR PANEL")
    print("costo: -10 energía, -3 tiempo y desactiva la alarma")

    print("3.DESCANSAR")
    print("costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra")

    opcion = input("Elija una opcion: ")
    print("")
    while not opcion.isdigit():
        print("Solo puede usar numeros")
        opcion = input("Elija una opcion: ")
    print("")
    if opcion == "1":
        print("Forzar cerradura")
        energia -= 20
        tiempo -= 2

        if energia < 40:
            print("Peligro! alarma apunto de activarse!")
            riezgo_alarma = input("Introducir numero del 1 al 3: ")
            while not riezgo_alarma.isdigit() or riezgo_alarma not in ("1", "2", "3"):
                print("Debe ser un numero del 1 al 3")
                riezgo_alarma = input("Introducir numero del 1 al 3: ")
            if riezgo_alarma == "3":
                alarma = True
                print("Se activo la alarma")
            else:
                cerraduras_abiertas += 1
                anti_spam +=1
        else:
            cerraduras_abiertas += 1
            anti_spam +=1
        if anti_spam >= 3:
            print("la cerradura se trabó")
            alarma = True
            bloqueo = 1
        print(f"Energia: {energia}| Tiempo: {tiempo}| Cerraduras {cerraduras_abiertas}| Alarma: {alarma}\n")
        print("")
    elif opcion == "2":
        print("Hackear panel.")
        alarma = False
        energia -= 10
        tiempo -= 3
        print("4 pasos disponibles...")
        for i in range(1, 5):
            print("Paso", i)
            pasos = input("Introducir una letra: ")
            while not pasos.isalpha():
                print("Error: Solo se admiten letras en el codigo.")
                pasos = input("Introducir una letra: ")
            codigo_parcial += pasos
            print(f"Codigo actual: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas +=1
        print(f"Energia: {energia}| Tiempo: {tiempo}| Cerraduras {cerraduras_abiertas}| Alarma: {alarma}\n")
        print("")
    elif opcion == "3":
        print("Descansar")
        if energia == 100:
            print("Energia al maximo, no se puede sumar mas")
        elif energia == 95:
            print("Energia al 95%, solo suma 5")
            energia += 5
        elif energia == 90:
            print("Energia al 90%, solo suma 10")
            energia += 10
        elif  energia <= 85:
            energia += 15
        tiempo -= 1
        if alarma == True:
            energia -= 10
        print(f"Energia: {energia}| Tiempo: {tiempo}| Cerraduras {cerraduras_abiertas}| Alarma: {alarma}\n")
        print("")
if energia <= 0 or tiempo <= 0:
    print("Game Over")
elif alarma == True and tiempo <= 3:
    print("Game Over")
elif bloqueo == 1:
    print("Fallo en la cerradura, se bloqueo el sistema")
    print("Game Over")
elif cerraduras_abiertas == 3:
    print(f"Felicidades sr {agente} mision cumplida.")