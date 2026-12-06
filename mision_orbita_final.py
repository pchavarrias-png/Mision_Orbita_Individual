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


