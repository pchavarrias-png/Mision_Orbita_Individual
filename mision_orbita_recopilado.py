# Proyecto: Mision Orbita - Entrega Final
# Curso: Principios de Programacion 1
# Descripcion: Sistema integrado de exploracion espacial

# CONSTANTES

COMBUSTIBLE_POR_DIA = 8
RESERVA_COMBUSTIBLE = 10
OXIGENO_POR_TRIPULANTE = 2
RESERVA_OXIGENO = 5
ENERGIA_POR_DIA = 5
RESERVA_ENERGIA = 10
RESERVA_PROVISIONES = 3

LIMITE_MARGEN_BAJO = 10

# TUPLA DE DESTINOS DISPONIBLES

DESTINOS = ("Luna", "Marte", "Europa")
# DICCIONARIO DE INFORMACION DE LOS DESTINOS

DATOS_DESTINOS = {
    "Luna": {
        "dias_ida": 3,
        "dias_regreso": 3,
        "valor_cientifico": 30
    },
    "Marte": {
        "dias_ida": 5,
        "dias_regreso": 5,
        "valor_cientifico": 60
    },
    "Europa": {
        "dias_ida": 7,
        "dias_regreso": 7,
        "valor_cientifico": 90
    }
}

# RUTINA 10: CALCULAR COMBUSTIBLE

def calcular_combustible(dias_ida, dias_regreso):
    combustible_ida = dias_ida * COMBUSTIBLE_POR_DIA
    combustible_regreso = dias_regreso * COMBUSTIBLE_POR_DIA
    reserva = RESERVA_COMBUSTIBLE

    combustible_total = combustible_ida + combustible_regreso + reserva

    return combustible_ida, combustible_regreso, reserva, combustible_total

# CASOS DE PRUEBA - CALCULAR COMBUSTIBLE

# print(calcular_combustible(3, 3))
# print(calcular_combustible(5, 5))
# print(calcular_combustible(7, 7))

# RUTINA 1: CALCULAR RECURSOS REQUERIDOS

def calcular_recursos_requeridos(dias_viaje, tripulacion):

    combustible_ida = dias_viaje * COMBUSTIBLE_POR_DIA

    combustible_regreso = dias_viaje * COMBUSTIBLE_POR_DIA

    combustible_total = combustible_ida + combustible_regreso + RESERVA_COMBUSTIBLE

    oxigeno_requerido = dias_viaje * tripulacion * OXIGENO_POR_TRIPULANTE + RESERVA_OXIGENO

    energia_requerida = dias_viaje * ENERGIA_POR_DIA + RESERVA_ENERGIA

    provisiones_requeridas = dias_viaje * tripulacion + RESERVA_PROVISIONES

    return combustible_total, oxigeno_requerido, energia_requerida, provisiones_requeridas
# CASOS DE PRUEBA - RUTINA 1

# Prueba 1: Viaje de 3 dias con 2 tripulantes
# print(calcular_recursos_requeridos(3, 2))
# Resultado esperado: (58, 17, 25, 9)

# Prueba 2: Viaje de 5 dias con 4 tripulantes
# print(calcular_recursos_requeridos(5, 4))
# Resultado esperado: (90, 45, 35, 23)


# RUTINA 2: VERIFICAR EL COMBUSTIBLE

def verificar_combustible(combustible_disponible, combustible_total):

    combustible_adicional = combustible_disponible - combustible_total

    combustible_suficiente = combustible_disponible >= combustible_total

    if combustible_adicional < LIMITE_MARGEN_BAJO:
        print("Advertencia: el margen adicional de combustible es bajo.")

    return combustible_suficiente, combustible_adicional

# CASOS DE PRUEBA - RUTINA 2

# Prueba 1: Combustible suficiente
# print(verificar_combustible(100, 58))
# Resultado esperado: (True, 42)

# Prueba 2: Margen de combustible bajo
# print(verificar_combustible(60, 58))
# Resultado esperado: (True, 2)

# Prueba 3: Combustible insuficiente
# print(verificar_combustible(50, 58))
# Resultado esperado: (False, -8)

# RUTINA 3: VERIFICAR RECURSOS PARA LA TRIPULACION

def verificar_recursos_tripulacion(oxigeno_disponible, oxigeno_requerido, provisiones_disponibles, provisiones_requeridas):

    if oxigeno_disponible >= oxigeno_requerido and provisiones_disponibles >= provisiones_requeridas:
        recursos_suficientes = True
    else:
        recursos_suficientes = False

    return recursos_suficientes

# CASOS DE PRUEBA - RUTINA 3

# Prueba 1: Oxigeno y provisiones suficientes
# print(verificar_soporte_tripulacion(30, 17, 20, 9))
# Resultado esperado: True

# Prueba 2: Oxigeno insuficiente
# print(verificar_soporte_tripulacion(10, 17, 20, 9))
# Resultado esperado: False

# Prueba 3: Provisiones insuficientes
# print(verificar_soporte_tripulacion(30, 17, 5, 9))
# Resultado esperado: False

# Prueba 4: Recursos exactos
# print(verificar_soporte_tripulacion(17, 17, 9, 9))
# Resultado esperado: True

# RUTINA 4: AUTORIZAR LANZAMIENTO

def autorizar_lanzamiento(combustible_disponible, combustible_total,
                          oxigeno_disponible, oxigeno_requerido,
                          energia_disponible, energia_requerida,
                          provisiones_disponibles, provisiones_requeridas):

    combustible_suficiente = combustible_disponible >= combustible_total

    oxigeno_suficiente = oxigeno_disponible >= oxigeno_requerido

    energia_suficiente = energia_disponible >= energia_requerida

    provisiones_suficientes = provisiones_disponibles >= provisiones_requeridas

    lanzamiento_autorizado = (
        combustible_suficiente
        and oxigeno_suficiente
        and energia_suficiente
        and provisiones_suficientes
    )

    return lanzamiento_autorizado

# CASOS DE PRUEBA - RUTINA 4

# Prueba 1: Recursos suficientes
# print(autorizar_lanzamiento(100, 58, 30, 17, 40, 25, 20, 9))
# Resultado esperado: True

# Prueba 2: Combustible insuficiente
# print(autorizar_lanzamiento(50, 58, 30, 17, 40, 25, 20, 9))
# Resultado esperado: False

# Prueba 3: Oxigeno insuficiente
# print(autorizar_lanzamiento(100, 58, 10, 17, 40, 25, 20, 9))
# Resultado esperado: False

# Prueba 4: Recursos exactos
# print(autorizar_lanzamiento(58, 58, 17, 17, 25, 25, 9, 9))
# Resultado esperado: True



# RUTINA 5: SELECCIONAR DESTINO

def seleccionar_destino(opcion_destino):

    destino = ""
    dias_viaje = 0
    destino_valido = False

    match opcion_destino:

        case 1:
            destino = "Luna"
            dias_viaje = 3
            destino_valido = True

        case 2:
            destino = "Marte"
            dias_viaje = 5
            destino_valido = True

        case 3:
            destino = "Europa"
            dias_viaje = 7
            destino_valido = True

        case _:
            destino_valido = False

    return destino, dias_viaje, destino_valido

# CASOS DE PRUEBA - RUTINA 5

# Prueba 1: Seleccionar Luna
# print(seleccionar_destino(1))
# Resultado esperado: ('Luna', 3, True)

# Prueba 2: Seleccionar Marte
# print(seleccionar_destino(2))
# Resultado esperado: ('Marte', 5, True)

# Prueba 3: Seleccionar Europa
# print(seleccionar_destino(3))
# Resultado esperado: ('Europa', 7, True)

# Prueba 4: Destino invalido
# print(seleccionar_destino(4))
# Resultado esperado: ('', 0, False)


# RUTINA 9: PLANIFICAR MISION

def planificar_mision(opcion_destino, tripulacion,
                      combustible_disponible, oxigeno_disponible,
                      energia_disponible, provisiones_disponibles):

    destino, dias_viaje, destino_valido = seleccionar_destino(opcion_destino)

    lanzamiento_autorizado = False

    if destino_valido:

        combustible_total, oxigeno_requerido, energia_requerida, provisiones_requeridas = calcular_recursos_requeridos(dias_viaje, tripulacion)

        lanzamiento_autorizado = autorizar_lanzamiento(
            combustible_disponible, combustible_total,
            oxigeno_disponible, oxigeno_requerido,
            energia_disponible, energia_requerida,
            provisiones_disponibles, provisiones_requeridas
        )

    else:
        print("Opción de destino no válida. La misión no puede planificarse.")

    return destino, dias_viaje, lanzamiento_autorizado

# CASO DE PRUEBA - INTEGRACION

# Integracion de las rutinas 1, 4 y 5
# print(planificar_mision(2, 3, 100, 40, 40, 20))
# Resultado esperado: ('Marte', 5, True)

# CASOS DE PRUEBA - RUTINA 5

# Prueba 1: Seleccionar Luna
# print(seleccionar_destino(1))
# Resultado esperado: ('Luna', 3, True)

# Prueba 2: Seleccionar Marte
# print(seleccionar_destino(2))
# Resultado esperado: ('Marte', 5, True)

# Prueba 3: Seleccionar Europa
# print(seleccionar_destino(3))
# Resultado esperado: ('Europa', 7, True)

# Prueba 4: Destino invalido
# print(seleccionar_destino(4))
# Resultado esperado: ('', 0, False)



# RUTINA 6: SIMULAR VIAJE ESPACIAL

def simular_viaje(dias_viaje, tripulantes,
                  combustible, oxigeno,
                  energia, provisiones):

    # Calcular consumos diarios
    consumo_combustible = COMBUSTIBLE_POR_DIA
    consumo_oxigeno = tripulantes * OXIGENO_POR_TRIPULANTE
    consumo_energia = ENERGIA_POR_DIA
    consumo_provisiones = tripulantes

    # Variables de control
    dias_transcurridos = 0
    viaje_puede_continuar = True

    print("--- INICIO DEL VIAJE ESPACIAL ---")

    while dias_transcurridos < dias_viaje and viaje_puede_continuar:

        if (combustible >= consumo_combustible and
                oxigeno >= consumo_oxigeno and
                energia >= consumo_energia and
                provisiones >= consumo_provisiones):

            # Descontar recursos del dia
            combustible -= consumo_combustible
            oxigeno -= consumo_oxigeno
            energia -= consumo_energia
            provisiones -= consumo_provisiones

            # Registrar dia completado
            dias_transcurridos += 1

            print("Dia completado:", dias_transcurridos)
            print("Combustible restante:", combustible)
            print("Oxigeno restante:", oxigeno)
            print("Energia restante:", energia)
            print("Provisiones restantes:", provisiones)

        else:
            viaje_puede_continuar = False

    # Resultado final
    viaje_completado = dias_transcurridos == dias_viaje

    if viaje_completado:
        print("La nave llego al destino en", dias_transcurridos, "dias.")
        print("Recursos finales:")
        print("Combustible:", combustible)
        print("Oxigeno:", oxigeno)
        print("Energia:", energia)
        print("Provisiones:", provisiones)

    else:
        print("Viaje interrumpido en el dia", dias_transcurridos + 1)
        print("Dias completados:", dias_transcurridos)
        print("Recursos insuficientes:")

        if combustible < consumo_combustible:
            print("- Combustible insuficiente.")

        if oxigeno < consumo_oxigeno:
            print("- Oxigeno insuficiente.")

        if energia < consumo_energia:
            print("- Energia insuficiente.")

        if provisiones < consumo_provisiones:
            print("- Provisiones insuficientes.")

    return viaje_completado, dias_transcurridos, combustible, oxigeno, energia, provisiones

# CASOS DE PRUEBA - RUTINA 6

# Prueba 1: Viaje con recursos suficientes
# print(simular_viaje(2, 3, 20, 12, 10, 6))
# Resultado esperado: (True, 2, 4, 0, 0, 0)

# Prueba 2: Viaje con recursos exactos
# print(simular_viaje(2, 3, 16, 12, 10, 6))
# Resultado esperado: (True, 2, 0, 0, 0, 0)

# Prueba 3: Viaje interrumpido por falta de oxigeno
# print(simular_viaje(5, 3, 100, 18, 50, 30))
# Resultado esperado: (False, 3, 76, 0, 35, 21)



# RUTINA 7: EXPLORACION CIENTIFICA

def explorar_destino(energia_disponible, provisiones_disponibles, puntuaciones):

    # Inicializacion de variables
    puntos_cientificos = 0
    actividades_realizadas = 0
    muestras_recolectadas = 0

    exploracion_activa = True

    # Ciclo principal
    while exploracion_activa:

        print("MENU DE EXPLORACION CIENTIFICA")
        print("1. Analizar terreno")
        print("2. Recolectar muestra")
        print("3. Realizar observacion")
        print("4. Finalizar exploracion")

        opcion = int(input("Seleccione una opcion: "))

        # Condicional multiple
        match opcion:

            case 1:
                nombre_actividad = "Analizar terreno"
                energia_actividad = 8
                provisiones_actividad = 0
                puntos_actividad = 10

            case 2:
                nombre_actividad = "Recolectar muestra"
                energia_actividad = 12
                provisiones_actividad = 2
                puntos_actividad = 20

            case 3:
                nombre_actividad = "Realizar observacion"
                energia_actividad = 5
                provisiones_actividad = 0
                puntos_actividad = 8

            case 4:
                exploracion_activa = False

            case _:
                print("Opcion no valida.")

        # Validacion de recursos
        if opcion == 1 or opcion == 2 or opcion == 3:

            if (energia_disponible >= energia_actividad and
                    provisiones_disponibles >= provisiones_actividad):

                # Descontar recursos
                energia_disponible -= energia_actividad
                provisiones_disponibles -= provisiones_actividad

                # Actualizar contadores y acumulador
                actividades_realizadas += 1
                puntos_cientificos += puntos_actividad
                puntuaciones.append(puntos_actividad)

                if opcion == 2:
                    muestras_recolectadas += 1

                print("Actividad realizada:", nombre_actividad)
                print("Puntos obtenidos:", puntos_actividad)

            else:
                print("Recursos insuficientes para realizar la actividad.")
                print("La exploracion finaliza.")
                exploracion_activa = False

    # Resumen final
    print("RESUMEN DE LA EXPLORACION")
    print("Actividades realizadas:", actividades_realizadas)
    print("Muestras recolectadas:", muestras_recolectadas)
    print("Puntos cientificos:", puntos_cientificos)
    print("Energia restante:", energia_disponible)
    print("Provisiones restantes:", provisiones_disponibles)

    return actividades_realizadas, muestras_recolectadas, puntos_cientificos, energia_disponible, provisiones_disponibles

# ==========================================
# CASOS DE PRUEBA - RUTINA 7
# ==========================================

# Prueba 1: Exploracion exitosa
# Seleccionar opciones 1, 2, 3 y 4
# print(explorar_destino(30, 10))

# Prueba 2: Opcion invalida
# Seleccionar opciones 9 y 4
# print(explorar_destino(30, 10))

# Prueba 3: Energia insuficiente
# Seleccionar opcion 1
# print(explorar_destino(5, 10))

# Prueba 4: Provisiones insuficientes
# Seleccionar opcion 2
# print(explorar_destino(30, 1))

# RUTINA 8: EVALUACION DEL REGRESO Y SUPERVIVENCIA

def evaluar_regreso(tripulantes, dias_viaje,
                    combustible, oxigeno,
                    energia, provisiones):

    # Calcular recursos necesarios
    combustible_regreso = dias_viaje * COMBUSTIBLE_POR_DIA
    consumo_oxigeno = tripulantes * OXIGENO_POR_TRIPULANTE
    consumo_provisiones = tripulantes

    # Inicializar variables de control
    dias_transcurridos = 0
    regreso_activo = True
    regreso_completado = False
    supervivencia = 0

    print("--- EVALUACION DEL REGRESO ---")

    # Verificar combustible
    if combustible >= combustible_regreso:

        print("La nave tiene combustible suficiente para regresar.")

        # Ciclo de regreso
        while dias_transcurridos < dias_viaje and regreso_activo:

            if (combustible >= COMBUSTIBLE_POR_DIA and
                    oxigeno >= consumo_oxigeno and
                    energia >= ENERGIA_POR_DIA and
                    provisiones >= consumo_provisiones):

                # Descontar recursos
                combustible -= COMBUSTIBLE_POR_DIA
                oxigeno -= consumo_oxigeno
                energia -= ENERGIA_POR_DIA
                provisiones -= consumo_provisiones

                # Actualizar contador
                dias_transcurridos += 1

                print("Dia completado:", dias_transcurridos)
                print("Combustible restante:", combustible)
                print("Oxigeno restante:", oxigeno)
                print("Energia restante:", energia)
                print("Provisiones restantes:", provisiones)

            else:
                regreso_activo = False

                print("El regreso se interrumpio en el dia",
                      dias_transcurridos + 1)

                print("Recursos insuficientes:")

                if combustible < COMBUSTIBLE_POR_DIA:
                    print("- Combustible insuficiente")

                if oxigeno < consumo_oxigeno:
                    print("- Oxigeno insuficiente")

                if energia < ENERGIA_POR_DIA:
                    print("- Energia insuficiente")

                if provisiones < consumo_provisiones:
                    print("- Provisiones insuficientes")

        # Resultado del regreso
        if dias_transcurridos == dias_viaje:
            regreso_completado = True
            print("La tripulacion regreso exitosamente a la Tierra.")

        else:
            print("La tripulacion no completo el regreso.")

    # Tripulacion varada
    else:

        print("La tripulacion quedo varada en el destino.")

        # Calcular dias de supervivencia
        dias_oxigeno = oxigeno // consumo_oxigeno
        dias_energia = energia // ENERGIA_POR_DIA
        dias_provisiones = provisiones // tripulantes

        print("Dias por oxigeno:", dias_oxigeno)
        print("Dias por energia:", dias_energia)
        print("Dias por provisiones:", dias_provisiones)

        # Determinar el menor valor
        if dias_oxigeno <= dias_energia and dias_oxigeno <= dias_provisiones:
            supervivencia = dias_oxigeno

        elif dias_energia <= dias_oxigeno and dias_energia <= dias_provisiones:
            supervivencia = dias_energia

        else:
            supervivencia = dias_provisiones

        print("Supervivencia estimada:", supervivencia, "dias")

        # Identificar recursos limitantes
        print("Recurso(s) limitante(s):")

        if dias_oxigeno == supervivencia:
            print("- Oxigeno")

        if dias_energia == supervivencia:
            print("- Energia")

        if dias_provisiones == supervivencia:
            print("- Provisiones")

    return regreso_completado, dias_transcurridos, supervivencia, combustible, oxigeno, energia, provisiones


# CASOS DE PRUEBA - RUTINA 8

# Prueba 1: Regreso exitoso
# print(evaluar_regreso(2, 3, 30, 20, 20, 10))

# Prueba 2: Empate entre recursos limitantes
# print(evaluar_regreso(2, 5, 10, 12, 15, 6))

# Prueba 3: Regreso interrumpido por falta de oxigeno
# print(evaluar_regreso(2, 3, 30, 8, 20, 10))

# Prueba 4: Un recurso limitante
# print(evaluar_regreso(2, 5, 10, 8, 25, 10))

# RUTINA 11: CLASIFICAR RIESGO

def clasificar_riesgo(combustible_disponible, combustible_requerido,
                     oxigeno_disponible, oxigeno_requerido,
                     energia_disponible, energia_requerida,
                     provisiones_disponibles, provisiones_requeridas):

    margen_combustible = combustible_disponible - combustible_requerido
    margen_oxigeno = oxigeno_disponible - oxigeno_requerido
    margen_energia = energia_disponible - energia_requerida
    margen_provisiones = provisiones_disponibles - provisiones_requeridas

    if (margen_combustible < 0 or margen_oxigeno < 0
        or margen_energia < 0 or margen_provisiones < 0):

        riesgo = "Critico"

    elif (margen_combustible < LIMITE_MARGEN_BAJO
          or margen_oxigeno < LIMITE_MARGEN_BAJO
          or margen_energia < LIMITE_MARGEN_BAJO
          or margen_provisiones < LIMITE_MARGEN_BAJO):

        riesgo = "Moderado"

    else:
        riesgo = "Bajo"

    return riesgo

# CASOS DE PRUEBA - RUTINA 11

# Prueba 1: Riesgo critico
# print(clasificar_riesgo(50, 58, 30, 17, 40, 25, 20, 9))

# Prueba 2: Riesgo moderado
# print(clasificar_riesgo(60, 58, 30, 17, 40, 25, 20, 9))

# Prueba 3: Riesgo bajo
# print(clasificar_riesgo(100, 58, 30, 17, 40, 25, 20, 9))

# RUTINA 12: CALCULAR SUPERVIVENCIA

def calcular_supervivencia(tripulantes, oxigeno, energia, provisiones):

    dias_oxigeno = oxigeno // (tripulantes * OXIGENO_POR_TRIPULANTE)
    dias_energia = energia // ENERGIA_POR_DIA
    dias_provisiones = provisiones // tripulantes

    if dias_oxigeno <= dias_energia and dias_oxigeno <= dias_provisiones:
        supervivencia = dias_oxigeno

    elif dias_energia <= dias_oxigeno and dias_energia <= dias_provisiones:
        supervivencia = dias_energia

    else:
        supervivencia = dias_provisiones

    print("Dias de supervivencia:", supervivencia)

    if dias_oxigeno == supervivencia:
        print("Recurso limitante: Oxigeno")

    if dias_energia == supervivencia:
        print("Recurso limitante: Energia")

    if dias_provisiones == supervivencia:
        print("Recurso limitante: Provisiones")

    return supervivencia

# CASOS DE PRUEBA - RUTINA 12

# Prueba 1: Oxigeno como recurso limitante
# print(calcular_supervivencia(2, 8, 25, 8))

# Prueba 2: Energia como recurso limitante
# print(calcular_supervivencia(2, 20, 10, 10))

# Prueba 3: Provisiones como recurso limitante
# print(calcular_supervivencia(2, 20, 25, 6))

# Prueba 4: Empate entre los tres recursos
# print(calcular_supervivencia(2, 12, 15, 6))

# RUTINA 13: CONSULTAR DESTINOS

def consultar_destinos():

    #print("--- DESTINOS DISPONIBLES ---")

    contador = 0

    while contador < len(DESTINOS):

        destino = DESTINOS[contador]

        print("Destino:", destino)
        print("Dias de ida:", DATOS_DESTINOS[destino]["dias_ida"])
        print("Dias de regreso:", DATOS_DESTINOS[destino]["dias_regreso"])
        print("Valor cientifico:", DATOS_DESTINOS[destino]["valor_cientifico"])
        print("----------------------------")

        contador += 1

        # CASO DE PRUEBA - RUTINA 13

# consultar_destinos()

# RUTINA 14: BUSCAR DESTINO

def buscar_destino(nombre_buscado):

    contador = 0
    encontrado = False

    while contador < len(DESTINOS) and encontrado == False:

        destino = DESTINOS[contador]

        if destino == nombre_buscado:

            encontrado = True

            print("Destino encontrado:", destino)
            print("Dias de ida:", DATOS_DESTINOS[destino]["dias_ida"])
            print("Dias de regreso:", DATOS_DESTINOS[destino]["dias_regreso"])
            print("Valor cientifico:", DATOS_DESTINOS[destino]["valor_cientifico"])

        else:
            contador += 1

    if encontrado == False:
        print("Destino no encontrado")

    return encontrado

# CASOS DE PRUEBA - RUTINA 14

# Prueba 1: Primer destino
# print(buscar_destino("Luna"))

# Prueba 2: Destino intermedio
# print(buscar_destino("Marte"))

# Prueba 3: Ultimo destino
# print(buscar_destino("Europa"))

# Prueba 4: Destino inexistente
# print(buscar_destino("Jupiter"))

# RUTINA 15: MOSTRAR ESTADO DE LA MISION

def mostrar_estado_mision(mision):

    if len(mision) == 0:

        print("Todavia no se ha preparado una mision")

    else:

        print("--- ESTADO ACTUAL DE LA MISION ---")

        print("Nombre:", mision["nombre"])
        print("Destino:", mision["destino"])
        print("Tripulantes:", mision["tripulantes"])
        print("Estado:", mision["estado"])

        print("--- RECURSOS DISPONIBLES ---")

        print("Combustible:", mision["combustible"])
        print("Oxigeno:", mision["oxigeno"])
        print("Energia:", mision["energia"])
        print("Provisiones:", mision["provisiones"])

        print("--- PROGRESO DE LA MISION ---")

        print("Dias transcurridos:", mision["dias_transcurridos"])
        print("Actividades realizadas:", mision["actividades"])
        print("Muestras recolectadas:", mision["muestras"])
        print("Puntos cientificos:", mision["puntos_cientificos"])

        # CASOS DE PRUEBA - RUTINA 15

# Prueba 1: Mision no preparada

# mostrar_estado_mision({})

# Prueba 2: Mision preparada

# mision_prueba = {
#     "nombre": "Mision Orbita",
#     "destino": "Marte",
#     "tripulantes": 3,
#     "estado": "Preparada",
#     "combustible": 100,
#     "oxigeno": 40,
#     "energia": 40,
#     "provisiones": 20,
#     "dias_transcurridos": 0,
#     "actividades": 0,
#     "muestras": 0,
#     "puntos_cientificos": 0
# }

# mostrar_estado_mision(mision_prueba)

# RUTINA 16: ORDENAR PUNTUACIONES

def ordenar_puntuaciones(puntuaciones, opcion):

    lista_ordenada = puntuaciones.copy()

    i = 0

    while i < len(lista_ordenada) - 1:

        j = 0

        while j < len(lista_ordenada) - 1 - i:

            if opcion == 1:

                if lista_ordenada[j] > lista_ordenada[j + 1]:

                    auxiliar = lista_ordenada[j]
                    lista_ordenada[j] = lista_ordenada[j + 1]
                    lista_ordenada[j + 1] = auxiliar

            elif opcion == 2:

                if lista_ordenada[j] < lista_ordenada[j + 1]:

                    auxiliar = lista_ordenada[j]
                    lista_ordenada[j] = lista_ordenada[j + 1]
                    lista_ordenada[j + 1] = auxiliar

            j += 1

        i += 1

    return lista_ordenada

# CASOS DE PRUEBA - RUTINA 16

# Prueba 1: Orden ascendente
# print(ordenar_puntuaciones([10, 20, 8], 1))

# Prueba 2: Orden descendente
# print(ordenar_puntuaciones([10, 20, 8], 2))

# Prueba 3: Puntuaciones repetidas
# print(ordenar_puntuaciones([20, 8, 20, 10], 1))

# Prueba 4: Lista vacia
# print(ordenar_puntuaciones([], 1))

# CASOS DE PRUEBA - RUTINA 16

# Prueba 1: Orden ascendente
# print(ordenar_puntuaciones([10, 20, 8], 1))

# Prueba 2: Orden descendente
# print(ordenar_puntuaciones([10, 20, 8], 2))

# Prueba 3: Puntuaciones repetidas
# print(ordenar_puntuaciones([20, 8, 20, 10], 1))

# Prueba 4: Lista vacia
# print(ordenar_puntuaciones([], 1))

# RUTINA 17: MOSTRAR RESULTADOS CIENTIFICOS

def mostrar_resultados_cientificos(puntuaciones):

    if len(puntuaciones) == 0:

        print("No hay resultados cientificos registrados")

    else:

        cantidad = len(puntuaciones)
        total = 0
        mayor = puntuaciones[0]
        menor = puntuaciones[0]
        contador = 0

        while contador < cantidad:

            total += puntuaciones[contador]

            if puntuaciones[contador] > mayor:
                mayor = puntuaciones[contador]

            if puntuaciones[contador] < menor:
                menor = puntuaciones[contador]

            contador += 1

        promedio = total / cantidad

        print("--- RESULTADOS CIENTIFICOS ---")
        print("Cantidad de actividades:", cantidad)
        print("Total de puntos:", total)
        print("Promedio:", promedio)
        print("Mayor puntuacion:", mayor)
        print("Menor puntuacion:", menor)

        print("Orden ascendente:", ordenar_puntuaciones(puntuaciones, 1))
        print("Orden descendente:", ordenar_puntuaciones(puntuaciones, 2))

        # CASOS DE PRUEBA - RUTINA 17

# Prueba 1: Varias puntuaciones
# mostrar_resultados_cientificos([10, 20, 8])

# Prueba 2: Una sola puntuacion
# mostrar_resultados_cientificos([20])

# Prueba 3: Puntuaciones repetidas
# mostrar_resultados_cientificos([10, 10, 10])

# Prueba 4: Lista vacia
# mostrar_resultados_cientificos([])

# CASOS DE PRUEBA - RUTINA 17

# Prueba 1: Varias puntuaciones
# mostrar_resultados_cientificos([10, 20, 8])

# Prueba 2: Una sola puntuacion
# mostrar_resultados_cientificos([20])

# Prueba 3: Puntuaciones repetidas
# mostrar_resultados_cientificos([10, 10, 10])

# Prueba 4: Lista vacia
# mostrar_resultados_cientificos([])

# RUTINA 18: MOSTRAR BITACORA

def mostrar_bitacora(bitacora):

    if len(bitacora) == 0:

        print("No hay acontecimientos registrados")

    else:

        print("--- BITACORA DE LA MISION ---")

        contador = 0

        while contador < len(bitacora):

            print(contador + 1, "-", bitacora[contador])

            contador += 1

# CASOS DE PRUEBA - RUTINA 18

# Prueba 1: Bitacora con varios acontecimientos
# mostrar_bitacora([
#     "Mision preparada",
#     "Lanzamiento autorizado",
#     "Llegada al destino"
# ])

# Prueba 2: Un solo acontecimiento
# mostrar_bitacora(["Mision preparada"])

# Prueba 3: Bitacora vacia
# mostrar_bitacora([])

# CASOS DE PRUEBA - RUTINA 18

# Prueba 1: Bitacora con varios acontecimientos
# mostrar_bitacora([
#     "Mision preparada",
#     "Lanzamiento autorizado",
#     "Llegada al destino"
# ])

# Prueba 2: Un solo acontecimiento
# mostrar_bitacora(["Mision preparada"])

# Prueba 3: Bitacora vacia
# mostrar_bitacora([])

# RUTINA 19: MOSTRAR RESUMEN FINAL

def mostrar_resumen_final(mision):

    if len(mision) == 0:

        print("Todavia no se ha preparado una mision")

    elif mision["regreso_evaluado"] == False and mision["llegada"] == True:

        print("Primero debe evaluar el regreso")

    else:

        if mision["llegada"] == True:

            if mision["actividades"] > 0:

                if mision["regreso_posible"] == True:
                    resultado = "Mision exitosa"

                else:
                    resultado = "Exito parcial"

            elif mision["regreso_posible"] == True:

                resultado = "Mision sin exploracion"

            else:

                resultado = "Mision varada sin exploracion"

        else:

            if mision["estado"] == "Fallida":
                resultado = "Mision fallida"
            else:
                resultado = "Mision pendiente"

        print("--- RESUMEN FINAL DE LA MISION ---")

        print("Nombre:", mision["nombre"])
        print("Destino:", mision["destino"])
        print("Tripulantes:", mision["tripulantes"])

        print("Dias planificados de ida:", mision["dias_viaje"])
        print("Dias transcurridos:", mision["dias_transcurridos"])

        print("--- RECURSOS RESTANTES ---")

        print("Combustible:", mision["combustible"])
        print("Oxigeno:", mision["oxigeno"])
        print("Energia:", mision["energia"])
        print("Provisiones:", mision["provisiones"])

        print("--- RESULTADOS CIENTIFICOS ---")

        print("Actividades realizadas:", mision["actividades"])
        print("Muestras recolectadas:", mision["muestras"])
        print("Puntos cientificos:", mision["puntos_cientificos"])

        if mision["regreso_evaluado"] == True:

            print("Regreso posible:", mision["regreso_posible"])

            margen_regreso = mision["combustible"] - mision["combustible_regreso"]

            print("Margen de combustible para regresar:", margen_regreso)

            if mision["regreso_posible"] == False:

                print("Dias de supervivencia:", mision["supervivencia"])

        print("Resultado final:", resultado)


        # CASOS DE PRUEBA - RUTINA 19

# mision_prueba = {
#     "nombre": "Mision Orbita",
#     "destino": "Marte",
#     "tripulantes": 3,
#     "estado": "Explorada",
#     "dias_viaje": 5,
#     "dias_transcurridos": 5,
#     "combustible": 60,
#     "oxigeno": 10,
#     "energia": 15,
#     "provisiones": 5,
#     "actividades": 3,
#     "muestras": 1,
#     "puntos_cientificos": 38,
#     "llegada": True,
#     "regreso_evaluado": True,
#     "regreso_posible": True,
#     "combustible_regreso": 40,
#     "supervivencia": 0
# }

# Prueba 1: Mision exitosa
# mostrar_resumen_final(mision_prueba)

# Prueba 2: Exito parcial
# mision_prueba["combustible"] = 20
# mision_prueba["regreso_posible"] = False
# mision_prueba["supervivencia"] = 1

# mostrar_resumen_final(mision_prueba)

# Prueba 3: Mision sin exploracion
# mision_prueba["combustible"] = 60
# mision_prueba["regreso_posible"] = True
# mision_prueba["actividades"] = 0
# mision_prueba["muestras"] = 0
# mision_prueba["puntos_cientificos"] = 0

# mostrar_resumen_final(mision_prueba)

# Prueba 4: Mision fallida
# mision_prueba["llegada"] = False
# mision_prueba["estado"] = "Fallida"
# mision_prueba["regreso_evaluado"] = False

# mostrar_resumen_final(mision_prueba)

# Prueba 5: Mision no preparada
# mostrar_resumen_final({})

# RUTINA 20: MENU PRINCIPAL

def main():
    mision = {}
    bitacora = []
    puntuaciones = []
    continuar = True

    while continuar:
        print("==================================")
        print("          MISION ORBITA")
        print("==================================")
        print("1. Preparar mision")
        print("2. Mostrar estado de la mision")
        print("3. Evaluar lanzamiento")
        print("4. Iniciar viaje espacial")
        print("5. Explorar destino")
        print("6. Evaluar regreso")
        print("7. Consultar bitacora")
        print("8. Mostrar resultados")
        print("9. Salir")
        print("10. Buscar destino")
        print("==================================")
        opcion = input("Seleccione una opcion: ")

        match opcion:
            case "1":
                nombre = input("Nombre de la mision: ")
                tripulantes = int(input("Cantidad de tripulantes: "))
                consultar_destinos()
                print("1. Luna")
                print("2. Marte")
                print("3. Europa")
                opcion_destino = int(input("Seleccione el destino: "))
                destino, dias_viaje, destino_valido = seleccionar_destino(opcion_destino)

                if destino_valido and tripulantes > 0:
                    combustible = int(input("Combustible disponible: "))
                    oxigeno = int(input("Oxigeno disponible: "))
                    energia = int(input("Energia disponible: "))
                    provisiones = int(input("Provisiones disponibles: "))

                    if combustible >= 0 and oxigeno >= 0 and energia >= 0 and provisiones >= 0:
                        mision = {
                            "nombre": nombre,
                            "destino": destino,
                            "tripulantes": tripulantes,
                            "estado": "Preparada",
                            "dias_viaje": dias_viaje,
                            "dias_transcurridos": 0,
                            "combustible": combustible,
                            "oxigeno": oxigeno,
                            "energia": energia,
                            "provisiones": provisiones,
                            "actividades": 0,
                            "muestras": 0,
                            "puntos_cientificos": 0,
                            "llegada": False,
                            "lanzamiento_autorizado": False,
                            "regreso_evaluado": False,
                            "regreso_posible": False,
                            "combustible_regreso": dias_viaje * COMBUSTIBLE_POR_DIA,
                            "supervivencia": 0
                        }
                        bitacora = []
                        puntuaciones = []
                        bitacora.append("Mision preparada")
                        print("Mision preparada correctamente")
                    else:
                        print("Los recursos no pueden ser negativos")
                else:
                    print("Destino o cantidad de tripulantes invalida")
            case "2":
                mostrar_estado_mision(mision)
            case "3":        
                if len(mision) == 0:
                    print("Primero debe preparar una mision")

                elif mision["estado"] != "Preparada":
                    print("La mision ya fue evaluada o iniciada")

                else:

                    combustible_total, oxigeno_requerido, energia_requerida, provisiones_requeridas = calcular_recursos_requeridos(
                        mision["dias_viaje"],
                        mision["tripulantes"]
                    )

                    riesgo = clasificar_riesgo(
                        mision["combustible"], combustible_total,
                        mision["oxigeno"], oxigeno_requerido,
                        mision["energia"], energia_requerida,
                        mision["provisiones"], provisiones_requeridas
                    )

                    autorizado = autorizar_lanzamiento(
                        mision["combustible"], combustible_total,
                        mision["oxigeno"], oxigeno_requerido,
                        mision["energia"], energia_requerida,
                        mision["provisiones"], provisiones_requeridas
                    )

                    mision["lanzamiento_autorizado"] = autorizado

                    print("--- EVALUACION DEL LANZAMIENTO ---")
                    print("Combustible requerido:", combustible_total)
                    print("Oxigeno requerido:", oxigeno_requerido)
                    print("Energia requerida:", energia_requerida)
                    print("Provisiones requeridas:", provisiones_requeridas)
                    print("Nivel de riesgo:", riesgo)

                    if autorizado:
                        mision["estado"] = "Autorizada"
                        bitacora.append("Lanzamiento autorizado")
                        print("Lanzamiento autorizado")

                    else:
                        bitacora.append("Lanzamiento rechazado")
                        print("Lanzamiento no autorizado")
            case "4":
             if len(mision) == 0:
                    print("Primero debe preparar una mision")
             elif mision["lanzamiento_autorizado"] == False:
                    print("El lanzamiento no ha sido autorizado")

             elif mision["estado"] != "Autorizada":
                    print("El viaje ya fue realizado")

             else:

                    llegada, dias_transcurridos, combustible, oxigeno, energia, provisiones = simular_viaje(
                        mision["dias_viaje"],
                        mision["tripulantes"],
                        mision["combustible"],
                        mision["oxigeno"],
                        mision["energia"],
                        mision["provisiones"]
                    )

                    mision["llegada"] = llegada
                    mision["dias_transcurridos"] = dias_transcurridos
                    mision["combustible"] = combustible
                    mision["oxigeno"] = oxigeno
                    mision["energia"] = energia
                    mision["provisiones"] = provisiones

                    if llegada:
                        mision["estado"] = "Llegada"
                        bitacora.append("Llegada al destino")

                    else:
                        mision["estado"] = "Fallida"
                        bitacora.append("Viaje interrumpido")
            case "5":
                            
                if len(mision) == 0:
                    print("Primero debe preparar una mision")

                elif mision["llegada"] == False:
                    print("Primero debe llegar al destino")

                elif mision["regreso_evaluado"] == True:
                    print("El regreso ya fue evaluado")

                else:
                    actividades, muestras, puntos, energia, provisiones = explorar_destino(
                        mision["energia"],
                        mision["provisiones"],
                        puntuaciones
                    )

                    mision["actividades"] += actividades
                    mision["muestras"] += muestras
                    mision["puntos_cientificos"] += puntos
                    mision["energia"] = energia
                    mision["provisiones"] = provisiones
                    mision["estado"] = "Explorada"

                    bitacora.append("Exploracion realizada")
            case "6":
                if len(mision) == 0:
                    print("Primero debe preparar una mision")

                elif mision["llegada"] == False:
                    print("Primero debe llegar al destino")

                else:
                    if mision["combustible"] >= mision["combustible_regreso"]:
                        mision["regreso_posible"] = True
                        print("Regreso posible")
                        bitacora.append("Regreso posible")

                    else:
                        mision["regreso_posible"] = False
                        print("Tripulacion varada")

                        mision["supervivencia"] = calcular_supervivencia(
                            mision["tripulantes"],
                            mision["oxigeno"],
                            mision["energia"],
                            mision["provisiones"]
                        )

                        bitacora.append("Tripulacion varada")

                    mision["regreso_evaluado"] = True
                
            case "7":
                mostrar_bitacora(bitacora)
            case "8":
                mostrar_resultados_cientificos(puntuaciones)
                mostrar_resumen_final(mision)
            case "10":
                buscar_destino(input("Nombre del destino: "))    
            case "9":
                continuar = False
                print("Fin del simulador Mision Orbita")
            case _:
                print("Opcion invalida")


main()
