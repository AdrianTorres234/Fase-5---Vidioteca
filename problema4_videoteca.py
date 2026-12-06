"""
=====================================================================
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (Código 213022)
Universidad Nacional Abierta y a Distancia - UNAD
Problema 4: Videoteca digital - Análisis de popularidad
Estudiante: Adrian Esneider Torres Villalobos
Grupo: 213022_1155
=====================================================================
Descripción:
    Analiza una matriz [Título, Año, Calificación, Género] y cuenta
    los títulos que cumplen simultáneamente dos criterios (calificación
    y año mínimos). Incluye filtro OPCIONAL por género con validación
    de texto, y validación exhaustiva de todas las entradas.
=====================================================================
"""

import math
from datetime import datetime


# =====================================================================
# CONSTANTES
# =====================================================================
UMBRAL_CALIFICACION_DEFECTO = 7.0
ANIO_LIMITE_DEFECTO = 2015

CALIFICACION_MIN = 1.0
CALIFICACION_MAX = 10.0

ANIO_MINIMO_VALIDO = 1888
ANIO_ACTUAL = datetime.now().year
ANIO_MAXIMO_VALIDO = ANIO_ACTUAL + 5

LONGITUD_MAXIMA_ENTRADA = 20


# =====================================================================
# MATRIZ DE DATOS: [Título, Año, Calificación, Género]
# =====================================================================
CATALOGO = [
    ["El Origen", 2010, 8.8, "Ciencia Ficción"],
    ["Interestelar", 2014, 8.6, "Ciencia Ficción"],
    ["Dune", 2021, 8.0, "Ciencia Ficción"],
    ["Parásitos", 2019, 8.5, "Drama"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Toy Story 3", 2010, 8.3, "Animación"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
    ["El Padrino", 1972, 9.2, "Drama"],
]


# =====================================================================
# LECTURA SEGURA
# =====================================================================
def leer_entrada(mensaje):
    """Lee entrada manejando Ctrl+C y EOF. Retorna '' si se interrumpe."""
    try:
        return input(mensaje).strip()
    except (EOFError, KeyboardInterrupt):
        print("\n  ⚠ Entrada interrumpida. Se usará el valor por defecto.")
        return ""


# =====================================================================
# PARSEO Y VALIDACIÓN NUMÉRICA
# =====================================================================
def parsear_float(texto):
    """Convierte texto a float seguro. Retorna None si es inválido."""
    if not texto or len(texto) > LONGITUD_MAXIMA_ENTRADA:
        return None
    if "e" in texto.lower():                     # Rechaza notación científica
        return None
    texto_norm = texto.replace(",", ".")         # Acepta coma decimal
    try:
        valor = float(texto_norm)
    except (ValueError, TypeError, OverflowError):
        return None
    if math.isnan(valor) or math.isinf(valor):   # Rechaza nan, inf, -inf
        return None
    return valor


def parsear_int(texto):
    """Convierte texto a int seguro. Retorna None si es inválido."""
    if not texto or len(texto) > LONGITUD_MAXIMA_ENTRADA:
        return None
    if "_" in texto:                             # Rechaza 2_020
        return None
    if "," in texto or "." in texto:             # Rechaza decimales
        return None
    if "e" in texto.lower():                     # Rechaza notación científica
        return None
    try:
        return int(texto)
    except (ValueError, TypeError):
        return None


# =====================================================================
# VALIDACIÓN DEL CATÁLOGO
# =====================================================================
def validar_catalogo(matriz):
    """Verifica integridad estructural de la matriz."""
    if not isinstance(matriz, list) or not matriz:
        return False, "La matriz está vacía o no es una lista."
    for i, fila in enumerate(matriz):
        if not isinstance(fila, (list, tuple)) or len(fila) != 4:
            return False, f"Fila {i}: debe tener exactamente 4 elementos."
        titulo, anio, calif, genero = fila
        if not isinstance(titulo, str) or not titulo.strip():
            return False, f"Fila {i}: título inválido."
        if not isinstance(anio, int) or anio < ANIO_MINIMO_VALIDO:
            return False, f"Fila {i}: año inválido."
        if not isinstance(calif, (int, float)) or not (
            CALIFICACION_MIN <= calif <= CALIFICACION_MAX
        ):
            return False, f"Fila {i}: calificación fuera del rango 1-10."
        if not isinstance(genero, str) or not genero.strip():
            return False, f"Fila {i}: género inválido."
    return True, "Catálogo válido."


# =====================================================================
# ENTRADAS VALIDADAS
# =====================================================================
def solicitar_umbral():
    """Solicita calificación (1-10) con validación exhaustiva."""
    while True:
        entrada = leer_entrada(
            f"Calificación mínima (1-10) "
            f"[Enter para {UMBRAL_CALIFICACION_DEFECTO}]: "
        )
        if not entrada:
            return UMBRAL_CALIFICACION_DEFECTO
        valor = parsear_float(entrada)
        if valor is None:
            print(
                f"  ⚠ '{entrada}' no es un número válido. "
                f"Ingrese un número entre {CALIFICACION_MIN} y "
                f"{CALIFICACION_MAX}."
            )
            continue
        if not (CALIFICACION_MIN <= valor <= CALIFICACION_MAX):
            print(
                f"  ⚠ La calificación debe estar entre "
                f"{CALIFICACION_MIN} y {CALIFICACION_MAX}."
            )
            continue
        return valor


def solicitar_anio():
    """Solicita año límite con validación exhaustiva."""
    while True:
        entrada = leer_entrada(
            f"Año límite ({ANIO_MINIMO_VALIDO}-{ANIO_MAXIMO_VALIDO}) "
            f"[Enter para {ANIO_LIMITE_DEFECTO}]: "
        )
        if not entrada:
            return ANIO_LIMITE_DEFECTO
        valor = parsear_int(entrada)
        if valor is None:
            print(
                f"  ⚠ '{entrada}' no es un año válido. "
                f"Debe ingresar un número ENTERO sin decimales (ej: 2015)."
            )
            continue
        if not (ANIO_MINIMO_VALIDO <= valor <= ANIO_MAXIMO_VALIDO):
            print(
                f"  ⚠ El año debe estar entre "
                f"{ANIO_MINIMO_VALIDO} y {ANIO_MAXIMO_VALIDO}."
            )
            continue
        return valor


def solicitar_genero():
    """
    Solicita opcionalmente un género para filtrar.
    Valida que solo contenga letras y espacios.
    Enter = sin filtro.
    """
    while True:
        entrada = leer_entrada(
            "Filtrar por género (solo letras) "
            "[Enter para no filtrar]: "
        )
        if not entrada:
            return None
        # Solo letras y espacios (incluye tildes y ñ)
        if not all(c.isalpha() or c.isspace() for c in entrada):
            print(
                f"  ⚠ '{entrada}' contiene caracteres inválidos. "
                f"Ingrese solo letras (sin números ni símbolos)."
            )
            continue
        return entrada.strip()


def solicitar_criterios():
    """Solicita todos los criterios con validación individual."""
    print("\n--- CONFIGURACIÓN DE CRITERIOS DE POPULARIDAD ---")
    print("(Presione Enter para usar los valores por defecto)\n")
    umbral = solicitar_umbral()
    anio_limite = solicitar_anio()
    genero_filtro = solicitar_genero()
    return umbral, anio_limite, genero_filtro


# =====================================================================
# LÓGICA DE NEGOCIO
# =====================================================================
def mostrar_catalogo(matriz):
    """Muestra el catálogo en formato de tabla."""
    print("\n" + "=" * 78)
    print("             CATÁLOGO DE LA VIDEOTECA DIGITAL")
    print("=" * 78)
    print(f"{'Título':<30} {'Año':<8} {'Calificación':<14} {'Género'}")
    print("-" * 78)
    for titulo, anio, calificacion, genero in matriz:
        print(f"{titulo:<30} {anio:<8} {calificacion:<14.1f} {genero}")
    print("=" * 78)


def contar_titulos_populares(matriz, umbral, anio_limite, genero_filtro=None):
    """
    Cuenta los títulos que cumplen AMBOS criterios obligatorios
    (calificación >= umbral Y año >= anio_limite).
    Opcionalmente aplica filtro por género si genero_filtro no es None.
    """
    contador = 0
    titulos_populares = []
    for titulo, anio, calificacion, genero in matriz:
        cumple_calif = calificacion >= umbral
        cumple_anio = anio >= anio_limite
        cumple_genero = (
            genero_filtro is None
            or genero.lower() == genero_filtro.lower()
        )
        if cumple_calif and cumple_anio and cumple_genero:
            contador += 1
            titulos_populares.append(titulo)
    return contador, titulos_populares


# =====================================================================
# FUNCIÓN PRINCIPAL
# =====================================================================
def main():
    """Función principal con manejo global de errores."""
    try:
        # 0. Validar catálogo
        es_valido, mensaje = validar_catalogo(CATALOGO)
        if not es_valido:
            print(f"\n❌ Error crítico en el catálogo: {mensaje}")
            return

        # 1. Mostrar catálogo
        mostrar_catalogo(CATALOGO)

        # 2. Solicitar criterios (con validación)
        umbral, anio_limite, genero_filtro = solicitar_criterios()

        # 3. Contar títulos
        total, populares = contar_titulos_populares(
            CATALOGO, umbral, anio_limite, genero_filtro
        )

        # 4. Mostrar resultados
        print("\n" + "=" * 78)
        print("                 RESULTADO DEL ANÁLISIS")
        print("=" * 78)
        print("Criterios aplicados:")
        print(f"  - Calificación mayor o igual a: {umbral}")
        print(f"  - Año de lanzamiento mayor o igual a: {anio_limite}")
        print(
            f"  - Género: "
            f"{genero_filtro if genero_filtro else '(sin filtro)'}"
        )
        print(f"\nTotal de títulos que cumplen los criterios: {total}")

        if populares:
            print("\nListado de títulos que cumplen los criterios:")
            for i, titulo in enumerate(populares, start=1):
                print(f"  {i}. {titulo}")
        else:
            print("\nNingún título cumple con los criterios establecidos.")

        print("=" * 78)

    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("Por favor, reinicie el programa.")


# =====================================================================
# PUNTO DE ENTRADA
# =====================================================================
if __name__ == "__main__":
    main()