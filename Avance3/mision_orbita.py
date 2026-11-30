# Archivo: mision_orbita.py
# Proyecto: Misión Órbita
# Curso: SOFT-01 Principios de Programación 1
# Sección: SCV6
# Integrante: Gustavo Guevara Fuentes
# Fecha: 29/11/2026
# Versión: 1.0
# Propósito: Integrar la planificación, ejecución, exploración y seguimiento
# de misiones espaciales, incluyendo el regreso y el reporte final.

# ============================================================
# CONSTANTES Y ESTRUCTURAS DE DATOS
# ============================================================

DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))

# Cada actividad: (nombre, combustible, energía, provisiones, puntos)
ACTIVIDADES = (
    ("Analizar terreno", 0, 8, 0, 10),
    ("Recolectar muestra", 0, 12, 2, 20),
    ("Realizar observación", 0, 5, 0, 8),
    ("Sobrevolar la zona", 15, 3, 0, 25)
)

RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
RESULTADOS = (
    "Regreso exitoso",
    "Regreso interrumpido",
    "Tripulación varada",
    "No autorizada",
    "No planificada"
)

# Columnas de DESTINOS: (nombre, dias)
DES_NOMBRE = 0
DES_DIAS = 1

# Columnas de ACTIVIDADES: (nombre, combustible, energía, provisiones, puntos)
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4

# Posición de cada recurso en recursos, requeridos y consumo
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3

# Columnas de la matriz bitacora: [numero, actividad, puntos]
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2

# Columnas de la matriz historial: [numero, nombre, destino, resultado, puntos]
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4

# Constantes numéricas de las fórmulas y consumos
COMBUSTIBLE_POR_DIA = 8
RESERVA_COMBUSTIBLE = 10
OXIGENO_POR_TRIPULANTE_DIA = 2
RESERVA_OXIGENO = 5
ENERGIA_POR_DIA = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_POR_TRIPULANTE_DIA = 1
RESERVA_PROVISIONES = 3
TRAYECTOS_IDA_REGRESO = 2
MARGEN_MINIMO_COMBUSTIBLE = 10


# ============================================================
# COMPONENTE A: PREPARACIÓN Y AUTORIZACIÓN
# ============================================================

def mostrar_destinos():
    print("Destinos disponibles:")
    for posicion in range(len(DESTINOS)):
        destino = DESTINOS[posicion]
        print(
            str(posicion + 1) + ". " + destino[DES_NOMBRE]
            + " (" + str(destino[DES_DIAS]) + " días)"
        )


def leer_recursos():
    disponibles = []
    for recurso in RECURSOS:
        cantidad = int(input("Cantidad disponible de " + recurso + ": "))
        disponibles.append(cantidad)
    return disponibles


def calcular_requeridos(dias_viaje, tripulantes):
    combustible_requerido = (
        dias_viaje * COMBUSTIBLE_POR_DIA * TRAYECTOS_IDA_REGRESO
        + RESERVA_COMBUSTIBLE
    )
    oxigeno_requerido = (
        dias_viaje * OXIGENO_POR_TRIPULANTE_DIA
        * TRAYECTOS_IDA_REGRESO * tripulantes
        + RESERVA_OXIGENO
    )
    energia_requerida = (
        dias_viaje * ENERGIA_POR_DIA * TRAYECTOS_IDA_REGRESO
        + ENERGIA_EXPLORACION
    )
    provisiones_requeridas = (
        dias_viaje * tripulantes * TRAYECTOS_IDA_REGRESO
        * PROVISIONES_POR_TRIPULANTE_DIA
        + RESERVA_PROVISIONES
    )

    requeridos = [
        combustible_requerido,
        oxigeno_requerido,
        energia_requerida,
        provisiones_requeridas
    ]
    return requeridos


def mostrar_resumen(
    nombre_mision, nombre_destino, dias_viaje,
    tripulantes, disponibles, requeridos
):
    print("Misión:", nombre_mision)
    print("Destino:", nombre_destino)
    print("Duración del viaje de ida:", dias_viaje, "días")
    print("Tripulantes:", tripulantes)

    for posicion in range(len(RECURSOS)):
        nombre_recurso = RECURSOS[posicion].capitalize()
        print(
            nombre_recurso + ": disponible " + str(disponibles[posicion])
            + " | requerido " + str(requeridos[posicion])
        )

    margen = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    print("Margen adicional de combustible:", margen, "unidades")
    if margen < MARGEN_MINIMO_COMBUSTIBLE:
        print("Advertencia: el margen adicional de combustible es bajo.")


def autorizar_lanzamiento(disponibles, requeridos):
    autorizado = True

    for posicion in range(len(RECURSOS)):
        if disponibles[posicion] < requeridos[posicion]:
            autorizado = False

    return autorizado


# ============================================================
# COMPONENTE B: VIAJE DE IDA
# ============================================================

def calcular_consumo_diario(tripulantes):
    consumo = [
        COMBUSTIBLE_POR_DIA,
        OXIGENO_POR_TRIPULANTE_DIA * tripulantes,
        ENERGIA_POR_DIA,
        PROVISIONES_POR_TRIPULANTE_DIA * tripulantes
    ]
    return consumo


def viajar_al_destino(recursos, dias_viaje, tripulantes):
    consumo = calcular_consumo_diario(tripulantes)
    for posicion in range(len(RECURSOS)):
        recursos[posicion] = (
            recursos[posicion] - consumo[posicion] * dias_viaje
        )
    return recursos


def recursos_alcanzan(recursos, consumo):
    alcanzan = True
    posicion = 0

    while posicion < len(RECURSOS) and alcanzan:
        if recursos[posicion] < consumo[posicion]:
            alcanzan = False
        posicion = posicion + 1

    return alcanzan


def simular_trayecto(recursos, dias, tripulantes):
    consumo = calcular_consumo_diario(tripulantes)
    dias_completados = 0
    puede_continuar = True

    while dias_completados < dias and puede_continuar:
        if recursos_alcanzan(recursos, consumo):
            for posicion in range(len(RECURSOS)):
                recursos[posicion] = recursos[posicion] - consumo[posicion]

            dias_completados = dias_completados + 1
            print(
                "Día", dias_completados,
                "| Combustible:", recursos[COMBUSTIBLE],
                "| Oxígeno:", recursos[OXIGENO],
                "| Energía:", recursos[ENERGIA],
                "| Provisiones:", recursos[PROVISIONES]
            )
        else:
            puede_continuar = False

    return dias_completados


def mostrar_recursos(recursos):
    print("Recursos restantes:")
    for posicion in range(len(RECURSOS)):
        print(
            "- " + RECURSOS[posicion].capitalize() + ": "
            + str(recursos[posicion]) + " unidades"
        )


# ============================================================
# COMPONENTE C: EXPLORACIÓN CON BITÁCORA
# ============================================================

def mostrar_menu_actividades():
    for posicion in range(len(ACTIVIDADES)):
        print(
            str(posicion + 1) + ". "
            + ACTIVIDADES[posicion][ACT_NOMBRE]
        )
    print(str(len(ACTIVIDADES) + 1) + ". Finalizar exploración")


def explorar(recursos):
    bitacora = []
    terminar = False

    print("=== EXPLORACIÓN ===")

    while not terminar:
        mostrar_menu_actividades()
        opcion = int(input("Seleccione una actividad: "))

        if opcion >= 1 and opcion <= len(ACTIVIDADES):
            actividad = ACTIVIDADES[opcion - 1]
            puede_realizarse = (
                recursos[COMBUSTIBLE] >= actividad[ACT_COMBUSTIBLE]
                and recursos[ENERGIA] >= actividad[ACT_ENERGIA]
                and recursos[PROVISIONES] >= actividad[ACT_PROVISIONES]
            )

            if puede_realizarse:
                recursos[COMBUSTIBLE] = (
                    recursos[COMBUSTIBLE] - actividad[ACT_COMBUSTIBLE]
                )
                recursos[ENERGIA] = (
                    recursos[ENERGIA] - actividad[ACT_ENERGIA]
                )
                recursos[PROVISIONES] = (
                    recursos[PROVISIONES] - actividad[ACT_PROVISIONES]
                )

                registro = [
                    len(bitacora) + 1,
                    actividad[ACT_NOMBRE],
                    actividad[ACT_PUNTOS]
                ]
                bitacora.append(registro)

                print(
                    "Actividad realizada: " + actividad[ACT_NOMBRE]
                    + ". Puntos obtenidos: "
                    + str(actividad[ACT_PUNTOS])
                )
            else:
                print(
                    "Recursos insuficientes para realizar la actividad. "
                    "La exploración finaliza."
                )
                terminar = True

        elif opcion == len(ACTIVIDADES) + 1:
            print("Exploración finalizada por la tripulación.")
            terminar = True
        else:
            print("Opción no válida.")

    return bitacora


def contar_actividad(bitacora, nombre_actividad):
    cantidad = 0
    posicion = 0

    while posicion < len(bitacora):
        if bitacora[posicion][BIT_ACTIVIDAD] == nombre_actividad:
            cantidad = cantidad + 1
        posicion = posicion + 1

    return cantidad


def calcular_puntos(bitacora):
    puntos = 0
    posicion = 0

    while posicion < len(bitacora):
        puntos = puntos + bitacora[posicion][BIT_PUNTOS]
        posicion = posicion + 1

    return puntos


def mostrar_resumen_exploracion(bitacora, recursos):
    print("Actividades realizadas:", len(bitacora))
    print(
        "Muestras recolectadas:",
        contar_actividad(bitacora, "Recolectar muestra")
    )
    print("Puntos científicos:", calcular_puntos(bitacora))
    mostrar_recursos(recursos)


# ============================================================
# COMPONENTE D: REGRESO Y SUPERVIVENCIA
# ============================================================

def puede_regresar(recursos, dias_viaje):
    combustible_requerido = dias_viaje * COMBUSTIBLE_POR_DIA
    return recursos[COMBUSTIBLE] >= combustible_requerido


def calcular_supervivencia(recursos, tripulantes):
    dias_por_recurso = [
        recursos[OXIGENO] // (
            tripulantes * OXIGENO_POR_TRIPULANTE_DIA
        ),
        recursos[ENERGIA] // ENERGIA_POR_DIA,
        recursos[PROVISIONES] // (
            tripulantes * PROVISIONES_POR_TRIPULANTE_DIA
        )
    ]
    return dias_por_recurso


def obtener_limitantes(dias_por_recurso, minimo):
    limitantes = []
    posicion = 0

    while posicion < len(RECURSOS_VITALES):
        if dias_por_recurso[posicion] == minimo:
            limitantes.append(RECURSOS_VITALES[posicion])
        posicion = posicion + 1

    return limitantes


def regresar(recursos, dias_viaje, tripulantes):
    print("=== REGRESO ===")

    if puede_regresar(recursos, dias_viaje):
        dias_completados = simular_trayecto(
            recursos, dias_viaje, tripulantes
        )

        if dias_completados == dias_viaje:
            print("La tripulación regresó exitosamente a la Tierra.")
            mostrar_recursos(recursos)
            resultado = "Regreso exitoso"
        else:
            print(
                "El regreso se interrumpió en el día "
                 + str(dias_completados + 1) + "."
            )
            consumo = calcular_consumo_diario(tripulantes)
            for posicion in range(len(RECURSOS)):
                if recursos[posicion] < consumo[posicion]:
                    print(
                        "Recurso insuficiente: " + RECURSOS[posicion]
                    )
            print("La tripulación no completó el regreso.")
            resultado = "Regreso interrumpido"
    else:
        print("La tripulación quedó varada en el destino.")
        dias_por_recurso = calcular_supervivencia(recursos, tripulantes)

        for posicion in range(len(RECURSOS_VITALES)):
            print(
                "Días por " + RECURSOS_VITALES[posicion] + ": "
                + str(dias_por_recurso[posicion])
            )

        minimo = min(dias_por_recurso)
        limitantes = obtener_limitantes(dias_por_recurso, minimo)

        texto_limitantes = ""
        posicion = 0
        while posicion < len(limitantes):
            if posicion == 0:
                texto_limitantes = limitantes[posicion]
            else:
                texto_limitantes = (
                    texto_limitantes + ", " + limitantes[posicion]
                )
            posicion = posicion + 1

        print("Supervivencia estimada:", minimo, "días")
        print("Recurso(s) limitante(s):", texto_limitantes)
        resultado = "Tripulación varada"

    return resultado


# ============================================================
# COMPONENTE E: REPORTE FINAL ORDENADO
# ============================================================

def obtener_puntos_actividad(fila):
    return fila[BIT_PUNTOS]


def ordenar_bitacora(bitacora):
    bitacora_ordenada = sorted(
        bitacora,
        key=obtener_puntos_actividad,
        reverse=True
    )
    return bitacora_ordenada


def mostrar_reporte(mision, bitacora):
    print("=== REPORTE FINAL ===")
    print("Misión:", mision[MIS_NOMBRE])
    print("Destino:", mision[MIS_DESTINO])
    print("Resultado:", mision[MIS_RESULTADO])
    print("Puntos científicos:", mision[MIS_PUNTOS])
    print("Bitácora de exploración (de mayor a menor puntaje):")

    if len(bitacora) == 0:
        print("Sin actividades registradas.")
    else:
        bitacora_ordenada = ordenar_bitacora(bitacora)
        posicion = 0

        while posicion < len(bitacora_ordenada):
            fila = bitacora_ordenada[posicion]
            print(
                "#" + str(fila[BIT_NUMERO]) + " "
                + fila[BIT_ACTIVIDAD] + " - "
                + str(fila[BIT_PUNTOS]) + " puntos"
            )
            posicion = posicion + 1


def ejecutar_mision(numero):
    print("=== PLANIFICACIÓN ===")
    nombre_mision = input("Nombre de la misión: ")
    tripulantes = int(input("Cantidad de tripulantes: "))

    mostrar_destinos()
    opcion = int(input("Seleccione un destino: "))

    destino = "Ninguno"
    dias_viaje = 0
    recursos = []
    bitacora = []
    resultado = "No planificada"

    if opcion < 1 or opcion > len(DESTINOS):
        print(
            "Opción de destino no válida. "
            "La misión no puede planificarse."
        )
    else:
        destino_seleccionado = DESTINOS[opcion - 1]
        destino = destino_seleccionado[DES_NOMBRE]
        dias_viaje = destino_seleccionado[DES_DIAS]

        disponibles = leer_recursos()
        recursos = disponibles
        requeridos = calcular_requeridos(dias_viaje, tripulantes)

        mostrar_resumen(
            nombre_mision, destino, dias_viaje,
            tripulantes, disponibles, requeridos
        )

        autorizado = autorizar_lanzamiento(disponibles, requeridos)

        if autorizado:
            print("Lanzamiento autorizado.")
            print("=== VIAJE DE IDA ===")

            recursos = viajar_al_destino(
                recursos, dias_viaje, tripulantes
            )
            print(
                "La nave llegó a " + destino + " en "
                + str(dias_viaje) + " días."
            )
            mostrar_recursos(recursos)

            bitacora = explorar(recursos)
            mostrar_resumen_exploracion(bitacora, recursos)

            resultado = regresar(
                recursos, dias_viaje, tripulantes
            )
        else:
            print(
                "Lanzamiento no autorizado. "
                "La misión debe ser revisada."
            )
            resultado = "No autorizada"

    puntos = calcular_puntos(bitacora)
    mision = [numero, nombre_mision, destino, resultado, puntos]
    mostrar_reporte(mision, bitacora)

    return mision


# ============================================================
# COMPONENTE F: MENÚ PRINCIPAL E HISTORIAL DE MISIONES
# ============================================================

def mostrar_menu_principal():
    print("===== MISIÓN ÓRBITA =====")
    print("1. Planificar y ejecutar una misión")
    print("2. Ver historial de misiones")
    print("3. Salir")


def obtener_puntos_mision(mision):
    return mision[MIS_PUNTOS]


def ordenar_historial(historial):
    historial_ordenado = sorted(
        historial,
        key=obtener_puntos_mision,
        reverse=True
    )
    return historial_ordenado


def linea_mision(mision):
    texto = (
        "#" + str(mision[MIS_NUMERO]) + " "
        + mision[MIS_NOMBRE] + " | "
        + mision[MIS_DESTINO] + " | "
        + mision[MIS_RESULTADO] + " | "
        + str(mision[MIS_PUNTOS]) + " puntos"
    )
    return texto


def mostrar_historial(historial):
    print("=== HISTORIAL DE MISIONES ===")

    if len(historial) == 0:
        print("No hay misiones registradas.")
    else:
        historial_ordenado = ordenar_historial(historial)
        posicion = 0

        while posicion < len(historial_ordenado):
            print(linea_mision(historial_ordenado[posicion]))
            posicion = posicion + 1


def main():
    historial = []
    sistema_activo = True

    while sistema_activo:
        mostrar_menu_principal()
        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:
            mision = ejecutar_mision(len(historial) + 1)
            historial.append(mision)
        elif opcion == 2:
            mostrar_historial(historial)
        elif opcion == 3:
            sistema_activo = False
            print("Fin del sistema Misión Órbita.")
        else:
            print("Opción no válida.")


main()
