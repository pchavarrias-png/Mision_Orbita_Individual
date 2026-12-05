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


# RUTINA 1: CALCULAR RECURSOS REQUERIDOS

def calcular_recursos_requeridos(dias_viaje, tripulacion):

    combustible_ida = dias_viaje * COMBUSTIBLE_POR_DIA

    combustible_regreso = dias_viaje * COMBUSTIBLE_POR_DIA

    combustible_total = combustible_ida + combustible_regreso + RESERVA_COMBUSTIBLE

    oxigeno_requerido = dias_viaje * tripulacion * OXIGENO_POR_TRIPULANTE + RESERVA_OXIGENO

    energia_requerida = dias_viaje * ENERGIA_POR_DIA + RESERVA_ENERGIA

    provisiones_requeridas = dias_viaje * tripulacion + RESERVA_PROVISIONES

    return combustible_total, oxigeno_requerido, energia_requerida, provisiones_requeridas
# PRUEBA TEMPORAL DE LA RUTINA 1

print(calcular_recursos_requeridos(5, 4))