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

# PRUEBAS TEMPORALES DE LA RUTINA 4

print(autorizar_lanzamiento(100, 58, 30, 17, 40, 25, 20, 9))

print(autorizar_lanzamiento(50, 58, 30, 17, 40, 25, 20, 9))

print(autorizar_lanzamiento(100, 58, 10, 17, 40, 25, 20, 9))

print(autorizar_lanzamiento(58, 58, 17, 17, 25, 25, 9, 9))
