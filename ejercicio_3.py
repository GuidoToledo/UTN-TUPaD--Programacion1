# Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

lunes_1 = ""
lunes_2 = ""
lunes_3 = ""
lunes_4 = ""
martes_1 = ""
martes_2 = ""
martes_3 = ""
operador = input("Nombre del operador: ")
opcion = "0"
while not operador.isalpha():
    print("Error: solo se admiten letras.")
    operador = input("Nombre del operador: ")
print(f"Bienvenido {operador}")

while opcion != "5":
    opcion = input(" 1. Reservar turno\n 2. Cancelar turno (por nombre)\n 3. Ver agenda del día\n 4. Ver resumen general\n 5. Cerrar sistema\n")
    if opcion == "1":
        print("Reservar turno")
        opcion = "0"
        metodo = "0"
        estado_while =  0
        metodo = input("1. Puede elgir el dia y turno\n o \n2. recervar en el primer turno disponible\n")
        if metodo == "1":
            elegir_dia = input("Elegir día (1=Lunes, 2=Martes): ")
            elegir_turno = input("Que turno? El Lunes tiene 4  y el Martes tiene 3: ")
            if elegir_dia == "1" and elegir_turno == "1":
                if lunes_1 == "":
                    print("Turno disponible")
                    lunes_1 = input("Nombre del paciente: ")
                    while not lunes_1.isalpha():
                        print("Error: solo se admiten letras en el nombre del paciente")
                        lunes_1 = input("Nombre del paciente: ")
                    print("Turno guardado")
                else:
                    print("Turno ocupado, elegir otro turno")
            elif elegir_dia == "1" and elegir_turno == "2":
                if lunes_2 == "":
                    print("Turno disponible")
                    lunes_2 = input("Nombre del paciente: ")
                    while not lunes_2.isalpha():
                        print("Error: solo se admiten letras en el nombre del paciente")
                        lunes_2 = input("Nombre del paciente: ")
                    print("Turno guardado")
                else:
                    print("Turno ocupado, elegir otro turno")
            elif elegir_dia == "1" and elegir_turno == "3":
                if lunes_3 == "":
                    print("Turno disponible")
                    lunes_3 = input("Nombre del paciente: ")
                    while not lunes_3.isalpha():
                        print("Error: solo se admiten letras en el nombre del paciente")
                        lunes_3 = input("Nombre del paciente: ")
                    print("Turno guardado")
                else:
                    print("Turno ocupado, elegir otro turno")
            elif elegir_dia == "1" and elegir_turno == "4":
                if lunes_4 == "":
                    print("Turno disponible")
                    lunes_4 = input("Nombre del paciente: ")
                    while not lunes_4.isalpha():
                        print("Error: solo se admiten letras en el nombre del paciente")
                        lunes_4 = input("Nombre del paciente: ")
                    print("Turno guardado")
                else:
                    print("Turno ocupado, elegir otro turno")
            elif elegir_dia == "2" and elegir_turno == "1":
                if martes_1 == "":
                    print("Turno disponible")
                    martes_1 = input("Nombre del paciente: ")
                    while not martes_1.isalpha():
                        print("Error: solo se admiten letras en el nombre del paciente")
                        martes_1 = input("Nombre del paciente: ")
                    print("Turno guardado")
                else:
                    print("Turno ocupado, elegir otro turno")
            elif elegir_dia == "2" and elegir_turno == "2":
                if martes_2 == "":
                    print("Turno disponible")
                    martes_2 = input("Nombre del paciente: ")
                    while not martes_2.isalpha():
                        print("Error: solo se admiten letras en el nombre del paciente")
                        martes_2 = input("Nombre del paciente: ")
                    print("Turno guardado")
                else:
                    print("Turno ocupado, elegir otro turno")
            else:
                if martes_3 == "":
                    print("Turno disponible")
                    martes_3 = input("Nombre del paciente: ")
                    while not martes_3.isalpha():
                        print("Error: solo se admiten letras en el nombre del paciente")
                        martes_3 = input("Nombre del paciente: ")
                    print("Turno guardado")
                else:
                    print("Turno ocupado, elegir otro turno")
        else:
            print("Guardar en el primer espacio libre")
            if lunes_1 == "":
                print("El primer turno disponible es el primero del lunes")
                lunes_1 = input("Nombre del paciente: ")
                while not lunes_1.isalpha():
                    print("Error: solo se admiten letras en el nombre del paciente")
                    lunes_1 = input("Nombre del paciente: ")
                print("Turno guardado")
            elif lunes_2 == "":
                print("El primer turno disponible es el segundo del lunes")
                lunes_2 = input("Nombre del paciente: ")
                while not lunes_2.isalpha():
                    print("Error: solo se admiten letras en el nombre del paciente")
                    lunes_2 = input("Nombre del paciente: ")
                print("Turno guardado")
            elif lunes_3 == "":
                print("El primer turno disponible es el tercero del lunes")
                lunes_3 = input("Nombre del paciente: ")
                while not lunes_3.isalpha():
                    print("Error: solo se admiten letras en el nombre del paciente")
                    lunes_3 = input("Nombre del paciente: ")
                print("Turno guardado")
            elif lunes_4 == "":
                print("El primer turno disponible es el cuarto del lunes")
                lunes_4 = input("Nombre del paciente: ")
                while not lunes_4.isalpha():
                    print("Error: solo se admiten letras en el nombre del paciente")
                    lunes_4 = input("Nombre del paciente: ")
                print("Turno guardado")
            elif  martes_1 == "":
                print("El primer turno disponible es el primero del martes")
                martes_1 = input("Nombre del paciente: ")
                while not martes_1.isalpha():
                    print("Error: solo se admiten letras en el nombre del paciente")
                    martes_1 = input("Nombre del paciente: ")
                print("Turno guardado")
            elif martes_2 == "":
                print("El primer turno disponible es el segundo del martes")
                martes_2 = input("Nombre del paciente: ")
                while not martes_2.isalpha():
                    print("Error: solo se admiten letras en el nombre del paciente")
                    martes_2 = input("Nombre del paciente: ")
                print("Turno guardado")
            elif martes_3 == "":
                print("El primer turno disponible es el tercero del martes")
                martes_3 = input("Nombre del paciente: ")
                while not martes_3.isalpha():
                    print("Error: solo se admiten letras en el nombre del paciente")
                    martes_3 = input("Nombre del paciente: ")
                print("Turno guardado")
            else:
                print("Todos los turnos estan ocupados")
    elif opcion == "2":
        print("Canselar turno")
        nombre_paciente = input("Para cancelar un turno escriba el nombre del paciente: ")
        while not nombre_paciente.isalpha():
            print("El nombre solo debe contener letras")
            nombre_paciente = input("Nombre del paciente: ")
        cancelar_dia = input("Elegir día (1=Lunes, 2=Martes): ")
        cancelar_turno = input("Que turno? El Lunes tiene 4  y el Martes tiene 3: ")
        if cancelar_dia == "1" and cancelar_turno == "1" and lunes_1 == nombre_paciente:
            lunes_1 = ""
            print("Turno cancelado")
        elif cancelar_dia == "1" and cancelar_turno == "2" and lunes_2 == nombre_paciente:
            lunes_2 = ""
            print("Turno cancelado")
        elif cancelar_dia == "1" and cancelar_turno == "3" and lunes_3 == nombre_paciente:
            lunes_3 = ""
            print("Turno cancelado")
        elif cancelar_dia == "1" and cancelar_turno == "4" and lunes_4 == nombre_paciente:
            lunes_4 = ""
            print("Turno cancelado")
        elif cancelar_dia == "2" and cancelar_turno == "1" and martes_1 == nombre_paciente:
            martes_1 = ""
            print("Turno cancelado")
        elif cancelar_dia == "2" and cancelar_turno == "2" and martes_2 == nombre_paciente:
            martes_2 = ""
            print("Turno cancelado")
        elif cancelar_dia == "2" and cancelar_turno == "3" and martes_3 == nombre_paciente:
            martes_3 = ""
            print("Turno cancelado")
        else:
            print("Datos incorrectos o turno inexistente")
    elif opcion == "3":
        print("Ver agenda del dia")
        elegir_dia = input("Elegir día (1=Lunes, 2=Martes): ")
        agenda_lunes = ""
        agenda_martes = ""
        if elegir_dia == "1":
            if lunes_1 == "":
                agenda_lunes += "Primero del Lunes: Libre \n"
            else:
                agenda_lunes += (f"Primero del Lunes: {lunes_1} \n")
            if lunes_2 == "":
                agenda_lunes += "Segundo del Lunes: Libre \n"
            else:
                agenda_lunes += (f"Segundo del Lunes: {lunes_2} \n")
            if lunes_3 == "":
                agenda_lunes += "Tercero del Lunes: Libre \n"
            else:
                agenda_lunes += (f"Tercero del Lunes: {lunes_3} \n")
            if lunes_4 == "":
                agenda_lunes += "Cuarto del Lunes: Libre \n"
            else:
                agenda_lunes += (f"Cuarto del Lunes: {lunes_4} \n")
            print(agenda_lunes)
        else:
            if martes_1 == "":
                agenda_martes += "Primero del Martes: Libre \n"
            else:
                agenda_martes += (f"Primero del Martes: {martes_1}\n")
            if martes_2 == "":
                agenda_martes += "Segundo del Martes: Libre \n"
            else:
                agenda_martes += (f"Segundo del Martes: {martes_2} \n")
            if martes_3 == "":
                agenda_martes += "Tercero del Martes: Libre \n"
            else:
                agenda_martes += (f"Tercero del Martes: {martes_3} \n")
            print(agenda_martes)
    elif opcion == "4":
        print("Resumen general")
        print("Turnos ocupados y disponibles por día.")
        print("")
        agenda_lunes = ""
        ocupados_lunes = 0
        libres_lunes = 0
        ocupados_martes = 0
        libres_martes = 0
        agenda_martes = ""
        
        if lunes_1 == "":
            agenda_lunes += "Primero del Lunes: Libre \n"
            libres_lunes += 1
        else:
            agenda_lunes += (f"Primero del Lunes: {lunes_1} \n")
            ocupados_lunes += 1
        if lunes_2 == "":
            agenda_lunes += "Segundo del Lunes: Libre \n"
            libres_lunes += 1
        else:
            agenda_lunes += (f"Segundo del Lunes: {lunes_2} \n")
            ocupados_lunes += 1
        if lunes_3 == "":
            agenda_lunes += "Tercero del Lunes: Libre \n"
            libres_lunes += 1
        else:
            agenda_lunes += (f"Tercero del Lunes: {lunes_3} \n")
            ocupados_lunes += 1
        if lunes_4 == "":
            agenda_lunes += "Cuarto del Lunes: Libre \n"
            libres_lunes += 1
        else:
            agenda_lunes += (f"Cuarto del Lunes: {lunes_4} \n")
            ocupados_lunes += 1
        
        print(f"Agenda del Lunes.\n{agenda_lunes}")
        print(f"{libres_lunes} turnos disponibles.")
        print(f"{ocupados_lunes} turnos ocupados.")
        print("\n")
        
        if martes_1 == "":
            agenda_martes += "Primero del Martes: Libre \n"
            libres_martes += 1
        else:
            agenda_martes += (f"Primero del Martes: {martes_1}\n")
            ocupados_martes += 1
        if martes_2 == "":
            agenda_martes += "Segundo del Martes: Libre \n"
            libres_martes += 1
        else:
            agenda_martes += (f"Segundo del Martes: {martes_2} \n")
            ocupados_martes += 1
        if martes_3 == "":
            agenda_martes += "Tercero del Martes: Libre \n"
            libres_martes += 1
        else:
            agenda_martes += (f"Tercero del Martes: {martes_3} \n")
            ocupados_martes += 1

        print(f"Agenda del Martes.\n{agenda_martes}")
        print(f"{libres_martes} turnos disponibles.")
        print(f"{ocupados_martes} turnos ocupados.")
        print("")
        if ocupados_lunes > ocupados_martes:
            print("El Lunes es el dia con mas turnos")
        elif ocupados_lunes == ocupados_martes:
            print("Empate")
        else:
            print("El Martes es el dia con mas turnos")
        print("")
    else:
        opcion = "5"
        print("Cerrar sistema")
