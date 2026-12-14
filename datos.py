# Módulo 1 - Entrada y validación de datos
# Archivo: datos.py
# No importa ningún módulo: solo usa Python básico.
# Convierte lo que escribe el usuario en números válidos; si algo está mal,
# avisa con ValueError y un mensaje claro en español.

_INFINITO = float("inf")


def _es_finito(x):
    # False si x es nan o infinito
    return x == x and x != _INFINITO and x != -_INFINITO


def _a_float(trozo, parte):
    # Convierte un trozo de texto en float. "parte" es el valor completo que
    # escribió el usuario (sirve para el mensaje de error).
    if trozo == "" or not trozo.isascii() or "_" in trozo:
        raise ValueError(f"Hay un valor que no es número: {parte}")
    try:
        x = float(trozo)
    except ValueError:
        raise ValueError(f"Hay un valor que no es número: {parte}")
    if not _es_finito(x):
        raise ValueError(f"Hay un valor que no es número: {parte}")
    return x


def _convertir(parte):
    # Convierte una parte del texto: número normal o fracción como 1/2
    if "/" in parte:
        trozos = parte.split("/")
        if len(trozos) != 2:
            raise ValueError(f"Hay un valor que no es número: {parte}")
        numerador = _a_float(trozos[0], parte)
        denominador = _a_float(trozos[1], parte)
        if denominador == 0:
            raise ValueError(f"Fracción con denominador 0: {parte}")
        try:
            x = numerador / denominador
        except OverflowError:
            raise ValueError(f"Hay un valor que no es número: {parte}")
        if not _es_finito(x):
            raise ValueError(f"Hay un valor que no es número: {parte}")
        return x
    return _a_float(parte, parte)


def leer_numeros(texto):
    # Texto con varios números -> lista de float.
    # Separadores: coma, punto y coma, espacio o salto de línea.
    # El decimal se escribe con punto. Una fracción como 1/2 da 0.5.
    if not isinstance(texto, str):
        raise ValueError("Escribe los números como texto")
    partes = texto.replace(",", " ").replace(";", " ").split()
    if not partes:
        raise ValueError("Escribe al menos un número")
    return [_convertir(parte) for parte in partes]


def leer_numero(texto):
    # Texto con exactamente un número -> float.
    # Se usa para mu0, alfa, promedio, S y n.
    lista = leer_numeros(texto)
    if len(lista) != 1:
        raise ValueError("Escribe un solo número (el decimal se escribe con punto)")
    return lista[0]


def validar_muestra(lista):
    # Comprueba que haya al menos 2 datos. Devuelve la misma lista.
    if not isinstance(lista, (list, tuple)):
        raise ValueError("Escribe los datos como una lista de números")
    if len(lista) < 2:
        raise ValueError("Escribe al menos 2 datos")
    return lista


def validar_alfa(alfa):
    # Comprueba que alfa sea mayor que 0 y menor que 1. Devuelve el mismo float.
    if isinstance(alfa, bool) or not isinstance(alfa, (int, float)):
        raise ValueError("Alfa debe ser un número")
    if not (0 < alfa < 1):
        raise ValueError("Alfa debe ser mayor que 0 y menor que 1")
    return float(alfa)


def _numero(valor, nombre):
    # Comprueba que valor sea un número normal (no texto, no nan, no infinito)
    if (isinstance(valor, bool) or not isinstance(valor, (int, float))
            or not _es_finito(valor)):
        raise ValueError(f"{nombre} debe ser un número")
    return valor


def validar_resumen(n, media, s):
    # n entero de 2 o más (5.0 se acepta y se convierte en 5); s no negativa.
    # Devuelve {"n": ..., "media": ..., "s": ...}
    n = _numero(n, "n")
    media = _numero(media, "El promedio")
    s = _numero(s, "S")
    if n != int(n):
        raise ValueError("n debe ser un número entero")
    if n < 2:
        raise ValueError("n debe ser 2 o más")
    if s < 0:
        raise ValueError("S no puede ser negativa")
    return {"n": int(n), "media": float(media), "s": float(s)}


# ---------- Bloque de prueba ----------

if __name__ == "__main__":
    print(leer_numeros("8, 10, 9"))             # debe salir [8.0, 10.0, 9.0]
    print(leer_numeros("1/2"))                  # debe salir [0.5]
    try:
        leer_numeros("8, a")                    # debe dar error
    except ValueError as error:
        print("Error esperado:", error)
    try:
        validar_alfa(1.5)                       # debe dar error
    except ValueError as error:
        print("Error esperado:", error)
    print(validar_resumen(6, 13.5, 1.87))       # {'n': 6, 'media': 13.5, 's': 1.87}
