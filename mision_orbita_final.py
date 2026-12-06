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

# RUTINA 1: CALCULAR RECURSOS REQUERIDOS

def calcular_recursos_requeridos(dias_viaje, tripulacion):

    combustible_ida = dias_viaje * COMBUSTIBLE_POR_DIA

    combustible_regreso = dias_viaje * COMBUSTIBLE_POR_DIA

    combustible_total = combustible_ida + combustible_regreso + RESERVA_COMBUSTIBLE

    oxigeno_requerido = dias_viaje * tripulacion * OXIGENO_POR_TRIPULANTE + RESERVA_OXIGENO

    energia_requerida = dias_viaje * ENERGIA_POR_DIA + RESERVA_ENERGIA

    provisiones_requeridas = dias_viaje * tripulacion + RESERVA_PROVISIONES

    return combustible_total, oxigeno_requerido, energia_requerida, provisiones_requeridas


# RUTINA 2: VERIFICAR EL COMBUSTIBLE

def verificar_combustible(combustible_disponible, combustible_total):

    combustible_adicional = combustible_disponible - combustible_total

    combustible_suficiente = combustible_disponible >= combustible_total

    if combustible_adicional < LIMITE_MARGEN_BAJO:
        print("Advertencia: el margen adicional de combustible es bajo.")

    return combustible_suficiente, combustible_adicional

# RUTINA 3: VERIFICAR RECURSOS PARA LA TRIPULACION

def verificar_recursos_tripulacion(oxigeno_disponible, oxigeno_requerido, provisiones_disponibles, provisiones_requeridas):

    if oxigeno_disponible >= oxigeno_requerido and provisiones_disponibles >= provisiones_requeridas:
        recursos_suficientes = True
    else:
        recursos_suficientes = False

    return recursos_suficientes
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


# INTEGRACION DE LA PLANIFICACION DE LA MISION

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

# RUTINA 7: EXPLORACION CIENTIFICA

def explorar_destino(energia_disponible, provisiones_disponibles):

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

