#Arón Petersen  comisión 3                                                                                          20/08/2026

# Ejercicio 1: “Caja del Kiosco”
#Objetivo: Simular una compra con validaciones y cálculo de total.

nombre = input("Cliente: ")
while not nombre.isalpha() or nombre == "":
    print("Error: El nombre debe contener solo letras y no estar vacío.")
    nombre = input("Cliente: ")

cantidad_str = input("Cantidad de productos: ")
while not cantidad_str.isdigit() or int(cantidad_str) <= 0:
    print("Error: Debe ingresar un número entero positivo mayor a cero.")
    cantidad_str = input("Cantidad de productos: ")

cantidad_productos = int(cantidad_str)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad_productos + 1):
    precio_str = input(f"Producto {i} - Precio: ")
    while not precio_str.isdigit() or int(precio_str) < 0:
        print("Error: El precio debe ser un número entero positivo.")
        precio_str = input(f"Producto {i} - Precio: ")
    
    precio = int(precio_str)
    total_sin_descuento += precio

    tiene_descuento = input("Descuento (S/N): ").lower()
    while tiene_descuento not in ['s', 'n']:
        print("Error: Debe ingresar 'S' o 'N'.")
        tiene_descuento = input("Descuento (S/N): ").lower()

    if tiene_descuento == 's':
        precio_final = precio * 0.90
    else:
        precio_final = precio
        
    total_con_descuento += precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio_producto = float(total_con_descuento) / cantidad_productos

print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio_producto:.2f}")

#Ejercicio 2: “Acceso al Campus y Menú Seguro”
#Objetivo: Login con intentos + menú de acciones con validación estricta.

USUARIO_CORRECTO = "aron"
clave_correcta = "eltomba22"

intentos_maximos = 3
intento_actual = 1
acceso_concedido = False

while intento_actual <= intentos_maximos:
    print(f"Intento {intento_actual}/{intentos_maximos}")
    usuario_ingresado = input("Usuario: ")
    clave_ingresada = input("Clave: ")

    if usuario_ingresado == USUARIO_CORRECTO and clave_ingresada == clave_correcta:
        print("Acceso concedido.")
        acceso_concedido = True
        break
    else:
        print("Error: credenciales inválidas.\n")
        intento_actual += 1

if not acceso_concedido:
    print("Cuenta bloqueada")
else:
    while True:
        print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion = input("Opción: ")

        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue

        opcion_num = int(opcion)
        if opcion_num < 1 or opcion_num > 4:
            print("Error: opción fuera de rango.")
            continue

        if opcion_num == 1:
            print("Inscripto")

        elif opcion_num == 2:
            nueva_clave = input("Nueva clave: ")
            
            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.")
                continue
                
            confirmacion = input("Confirme nueva clave: ")
            
            if nueva_clave == confirmacion:
                clave_correcta = nueva_clave
                print("Clave cambiada con éxito.")
            else:
                print("Error: las claves no coinciden.")

        elif opcion_num == 3:
            print("Seguí alentando que el tomba va a salir campeón!!!.")

        elif opcion_num == 4:
            print("Sesión cerrada. ¡Hasta luego!")
            break

#Ejercicio 3: "Agenda de Turnos con Nombres (sin listas)”

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

operador = ""
while operador == "":
    nombre_ingresado = input("Ingrese el nombre del operador (solo letras): ")
    if nombre_ingresado.isalpha():
        operador = nombre_ingresado
    else:
        print("Error: El nombre debe contener solo letras.")

print(f"\n¡Bienvenido al sistema, {operador}!")

ejecutando = True
while ejecutando:
    print("\n--- MENÚ DE GESTIÓN DE TURNOS ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Seleccione una opción (1-5): ")
    
    if opcion == "1":
        dia = ""
        while dia != "1" and dia != "2":
            dia = input("Elegir día (1=Lunes, 2=Martes): ")
            if dia != "1" and dia != "2":
                print("Opción inválida. Ingrese 1 o 2.")
        
        paciente = ""
        while paciente == "":
            nombre_p = input("Ingrese el nombre del paciente (solo letras): ")
            if nombre_p.isalpha():
                paciente = nombre_p
            else:
                print("Error: El nombre debe contener solo letras.")
        
        if dia == "1":
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print(f"Error: El paciente {paciente} ya tiene un turno asignado el Lunes.")
            elif lunes1 == "":
                lunes1 = paciente
                print(f"Turno 1 del Lunes reservado para {paciente}.")
            elif lunes2 == "":
                lunes2 = paciente
                print(f"Turno 2 del Lunes reservado para {paciente}.")
            elif lunes3 == "":
                lunes3 = paciente
                print(f"Turno 3 del Lunes reservado para {paciente}.")
            elif lunes4 == "":
                lunes4 = paciente
                print(f"Turno 4 del Lunes reservado para {paciente}.")
            else:
                print("Lo sentimos, no hay turnos disponibles para el Lunes.")
                
        elif dia == "2":
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print(f"Error: El paciente {paciente} ya tiene un turno asignado el Martes.")
            elif martes1 == "":
                martes1 = paciente
                print(f"Turno 1 del Martes reservado para {paciente}.")
            elif martes2 == "":
                martes2 = paciente
                print(f"Turno 2 del Martes reservado para {paciente}.")
            elif martes3 == "":
                martes3 = paciente
                print(f"Turno 3 del Martes reservado para {paciente}.")
            else:
                print("Lo sentimos, no hay turnos disponibles para el Martes.")

    elif opcion == "2":
        dia = ""
        while dia != "1" and dia != "2":
            dia = input("Elegir día para cancelar (1=Lunes, 2=Martes): ")
            if dia != "1" and dia != "2":
                print("Opción inválida. Ingrese 1 o 2.")
                
        paciente = ""
        while paciente == "":
            nombre_p = input("Ingrese el nombre del paciente a cancelar (solo letras): ")
            if nombre_p.isalpha():
                paciente = nombre_p
            else:
                print("Error: El nombre debe contener solo letras.")
                
        encontrado = False
        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                encontrado = True
            elif lunes2 == paciente:
                lunes2 = ""
                encontrado = True
            elif lunes3 == paciente:
                lunes3 = ""
                encontrado = True
            elif lunes4 == paciente:
                lunes4 = ""
                encontrado = True
                
        elif dia == "2":
            if martes1 == paciente:
                martes1 = ""
                encontrado = True
            elif martes2 == paciente:
                martes2 = ""
                encontrado = True
            elif martes3 == paciente:
                martes3 = ""
                encontrado = True
                
        if encontrado:
            print(f"El turno de {paciente} ha sido cancelado con éxito.")
        else:
            print(f"No se encontró ningún paciente llamado {paciente} en el día seleccionado.")

    elif opcion == "3":
        dia = ""
        while dia != "1" and dia != "2":
            dia = input("Elegir día para ver agenda (1=Lunes, 2=Martes): ")
            if dia != "1" and dia != "2":
                print("Opción inválida. Ingrese 1 o 2.")
                
        print(f"\n--- Agenda del {'Lunes' if dia == '1' else 'Martes'} ---")
        if dia == "1":
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion == "4":
        ocupados_lunes = 0
        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1
        libres_lunes = 4 - ocupados_lunes
        
        ocupados_martes = 0
        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1
        libres_martes = 3 - ocupados_martes
        
        print("\n--- RESUMEN GENERAL ---")
        print(f"Lunes: {ocupados_lunes} ocupados / {libres_lunes} disponibles.")
        print(f"Martes: {ocupados_martes} ocupados / {libres_martes} disponibles.")
        
        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Día con más turnos: Empate entre Lunes y Martes")

    elif opcion == "5":
        print(f"\nCerrando sistema. ¡Hasta luego, {operador}!")
        ejecutando = False
        
    else:
        print("Opción no válida. Intente nuevamente.")

#Ejercicio 4: “Escape Room: La Bóveda”
#Historia
#Sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo limitados.
#Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.


energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0

print("=== AGENTE 007: OPERACIÓN BÓVEDA ===")

nombre_agente = input("Ingrese el nombre del agente: ")
while not nombre_agente.isalpha():
    print("Error: El nombre solo debe contener letras.")
    nombre_agente = input("Ingrese el nombre del agente: ")

print(f"\nBienvenido, Agente {nombre_agente}. Tu misión comienza ahora.\n")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    if alarma and tiempo <= 3:
        break

    print("=" * 40)
    print(f"ESTADO ACTUAL - Agente: {nombre_agente}")
    print(f"Energía: {energia} | Tiempo restante: {tiempo} h")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")
    print(f"Código parcial hackeado: [{codigo_parcial}] (Largo: {len(codigo_parcial)})")
    print(f"Alarma activa: {'SÍ 🚨' if alarma else 'NO'}")
    print("=" * 40)

    print("Seleccione su próximo movimiento:")
    print("1. Forzar cerradura (Costo: -20 energía, -2 tiempo)")
    print("2. Hackear panel (Costo: -10 energía, -3 tiempo)")
    print("3. Descansar (Costo: +15 energía, -1 tiempo)")
    
    opcion = input("Opción (1-3): ")
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        print("Opción inválida. Elija 1, 2 o 3.")
        opcion = input("Opción (1-3): ")
    
    
    if opcion == "1":
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1
        
        print("\n[!] Intentando forzar la cerradura...")
        
        if forzar_seguidas == 3:
            alarma = True
            print("❌ ¡La cerradura se trabó por insistir de la misma forma! Se activó la alarma.")
        else:
            if energia < 40:
                print("⚠️ ¡Tu energía es baja! Hay riesgo de activar la alarma.")
                numero_riesgo = input("Elija un número de predicción (1-3): ")
                while not numero_riesgo.isdigit() or numero_riesgo not in ["1", "2", "3"]:
                    print("Invalido. Debe ingresar un número entre 1 y 3.")
                    numero_riesgo = input("Elija un número de predicción (1-3): ")
                
                if numero_riesgo == "3":
                    alarma = True
                    print("🚨 ¡Te equivocaste! Saltaron las chispas y la alarma comenzó a sonar.")
            
            if not alarma:
                cerraduras_abiertas += 1
                print("✅ ¡Lograste abrir una cerradura con éxito!")

    elif opcion == "2":
        forzar_seguidas = 0
        
        energia -= 10
        tiempo -= 3
        
        print("\n[!] Conectando dispositivo de hackeo...")
        for paso in range(1, 5):
            print(f"Hackeando nodo {paso}/4... Procesando datos...")
            codigo_parcial += "A"
        
        print(f"Progreso actual del código: {codigo_parcial}")
        
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("💻 ¡El código parcial alcanzó la longitud necesaria! Se liberó una cerradura de forma remota.")
            else:
                print("El código se descifró, pero ya todas las cerraduras están abiertas.")

    elif opcion == "3":
        forzar_seguidas = 0
        
        energia += 15
        if energia > 100:
            energia = 100
            
        tiempo -= 1
        
        if alarma:
            energia -= 10
            print("\n[!] Intentas descansar, pero el ruido de la alarma te estresa y pierdes 10 de energía extra.")
        else:
            print("\n[+] Tomas un breve respiro. Recuperas energía.")

print("\n" + "="*40)
print("=== FIN DE LA MISIÓN ===")
print("="*40)

if cerraduras_abiertas == 3:
    print(f"¡VICTORIA! El Agente {nombre_agente} abrió las 3 cerraduras y aseguró el botín de la bóveda.")
elif alarma and tiempo <= 3 and cerraduras_abiertas < 3:
    print(f"DERROTA (Bloqueo): La alarma estaba activa y quedaban {tiempo} unidades de tiempo. El sistema se bloqueó por completo.")
elif energia <= 0:
    print(f"DERROTA: El Agente {nombre_agente} se quedó sin energía ({energia}) y colapsó antes de terminar.")
elif tiempo <= 0:
    print(f"DERROTA: Se acabó el tiempo ({tiempo} horas restantes). El equipo de seguridad del edificio llegó al lugar.")
else:
    print("Misión abortada por razones desconocidas.")

print(f"Resultados finales -> Cerraduras logradas: {cerraduras_abiertas}/3 | Energía: {energia} | Tiempo: {tiempo}")


#Ejercicio 5: “Escape Room:"La Arena del Gladiador"


nombre_valido = False
nombre_jugador = ""

while not nombre_valido:
    entrada = input("Introduce el nombre de tu Gladiador: ")
    if entrada.isalpha() and len(entrada) > 0:
        nombre_jugador = entrada
        nombre_valido = True
    else:
        print("Error: Solo se permiten letras")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado_base = 15
ataque_enemigo_base = 12
turno_gladiador = True
juego_activo = True

print(f"\n¡Bienvenido al coliseo, {nombre_jugador}!")
print("La batalla está por comenzar...\n")

while vida_jugador > 0 and vida_enemigo > 0:
    
    if turno_gladiador:
        print("-" * 40)
        print(f"ESTADO DE LA BATALLA:")
        print(f" HP {nombre_jugador}: {vida_jugador}")
        print(f" HP Enemigo: {vida_enemigo}")
        print(f" Pociones restantes: {pociones}")
        print("-" * 40)
        
        print("Selecciona tu acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")
        
        opcion_valida = False
        opcion = 0
        
        while not opcion_valida:
            entrada_menu = input("Elige una opción (1-3): ")
            
            if entrada_menu.isdigit():
                opcion = int(entrada_menu)
                if opcion == 1 or opcion == 2 or opcion == 3:
                    opcion_valida = True
                else:
                    print("Error: Opción inválida. Elige 1, 2 o 3.")
            else:
                print("Error: Por favor, introduce un número válido.")
        
        if opcion == 1:
            danio_final = float(ataque_pesado_base)
            if vida_enemigo < 20:
                danio_final = ataque_pesado_base * 1.5
                print("¡GOLPE CRÍTICO!")
            
            vida_enemigo -= int(danio_final)
            print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")
            
        elif opcion == 2:
            print(f"¡{nombre_jugador} ejecuta una Ráfaga Veloz!")
            for i in range(3):
                vida_enemigo -= 5
                print(" > Golpe conectado por 5 de daño")
                
        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                if vida_jugador > 100:
                    vida_jugador = 100
                pociones -= 1
                print(f"¡Te has curado! Tu HP actual es de {vida_jugador}.")
            else:
                print("¡No quedan pociones!")
                print("Pierdes el turno por buscar una poción vacía...")

        if vida_enemigo > 0:
            turno_gladiador = False
            
    else:
        print("\n[Turno del Enemigo]")
        vida_jugador -= ataque_enemigo_base
        print(f"¡El enemigo te atacó por {ataque_enemigo_base} puntos de daño!\n")
        
        turno_gladiador = True

print("\n" + "=" * 40)
if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre_jugador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
print("=" * 40)