# Módulo 4: procedimientos de t (intervalo, una media, dos grupos, pareada)
import estadistica as est
import distribucion as dist
import numpy as np


# ---------- Funciones auxiliares ----------

def _validar_n(*resumenes):
    # Cada resumen debe tener al menos 2 datos
    for r in resumenes:
        if r["n"] < 2:
            raise ValueError("Cada grupo debe tener al menos 2 datos")


def _validar_ee(ee):
    # Con error estándar 0 no se puede calcular t
    if ee == 0:
        raise ValueError("La dispersión es 0, no se puede calcular t")


def _decidir(t, t_critico, cola):
    # Regla de decisión según la cola
    if cola == "dos":
        return bool(abs(t) > t_critico)
    if cola == "der":
        return bool(t > t_critico)
    return bool(t < -t_critico)


def _armar(tipo, estimador, valor_h0, ee, t, nu, alfa, cola, t_critico, p,
           rechaza, intervalo, detalle):
    # Arma el diccionario resultado con las 13 claves y tipos normales
    return {
        "tipo": tipo,
        "estimador": float(estimador),
        "valor_h0": None if valor_h0 is None else float(valor_h0),
        "ee": float(ee),
        "t": None if t is None else float(t),
        "nu": float(nu),
        "alfa": float(alfa),
        "cola": cola,
        "t_critico": float(t_critico),
        "p": None if p is None else float(p),
        "rechaza": None if rechaza is None else bool(rechaza),
        "intervalo": (float(intervalo[0]), float(intervalo[1])),
        "detalle": detalle,
    }


def _intervalo(estimador, ee, nu, alfa):
    # Intervalo de dos lados con el valor de tabla de alfa/2
    tc = dist.valor_critico(nu, alfa, "dos")
    return (estimador - tc * ee, estimador + tc * ee)


def _prueba_media(r, valor_h0, alfa, cola, tipo):
    # Base común de una media y pareada
    _validar_n(r)
    n = r["n"]
    media = float(r["media"])
    s = float(r["s"])
    ee = est.error_estandar(s, n)
    _validar_ee(ee)
    t = (media - valor_h0) / ee
    nu = est.grados_libertad(n)
    t_critico = dist.valor_critico(nu, alfa, cola)
    p = dist.valor_p(t, nu, cola)
    rechaza = _decidir(t, t_critico, cola)
    intervalo = _intervalo(media, ee, nu, alfa)
    detalle = {"n": n, "media": media, "s": s}
    return _armar(tipo, media, valor_h0, ee, t, nu, alfa, cola, t_critico,
                  p, rechaza, intervalo, detalle)


# ---------- Funciones públicas ----------

def intervalo_confianza(r, alfa):
    # Intervalo de confianza para el promedio real
    _validar_n(r)
    n = r["n"]
    media = float(r["media"])
    s = float(r["s"])
    ee = est.error_estandar(s, n)
    _validar_ee(ee)
    nu = est.grados_libertad(n)
    tc = dist.valor_critico(nu, alfa, "dos")
    intervalo = (media - tc * ee, media + tc * ee)
    detalle = {"n": n, "media": media, "s": s}
    # Sin prueba: t, p, rechaza y valor_h0 quedan en None
    return _armar("intervalo", media, None, ee, None, nu, alfa, "dos", tc,
                  None, None, intervalo, detalle)


def prueba_una_media(r, mu0, alfa, cola="dos"):
    # H0: el promedio real es mu0
    return _prueba_media(r, float(mu0), alfa, cola, "una_media")


def prueba_dos_grupos(r1, r2, alfa, cola="dos", varianzas_iguales=True):
    # Comparación de dos grupos independientes
    _validar_n(r1, r2)
    n1, n2 = r1["n"], r2["n"]
    media1, media2 = float(r1["media"]), float(r2["media"])
    s1, s2 = float(r1["s"]), float(r2["s"])

    if varianzas_iguales:
        # Desviación combinada
        sp = est.desviacion_combinada(r1, r2)
        ee = sp * np.sqrt(1 / n1 + 1 / n2)
        nu = n1 + n2 - 2
    else:
        # Welch
        sp = None
        a = s1 ** 2 / n1
        b = s2 ** 2 / n2
        ee = np.sqrt(a + b)
        _validar_ee(ee)
        nu = (a + b) ** 2 / (a ** 2 / (n1 - 1) + b ** 2 / (n2 - 1))
    _validar_ee(ee)

    estimador = media1 - media2
    t = estimador / ee
    t_critico = dist.valor_critico(nu, alfa, cola)
    p = dist.valor_p(t, nu, cola)
    rechaza = _decidir(t, t_critico, cola)
    intervalo = _intervalo(estimador, ee, nu, alfa)
    detalle = {
        "n1": n1, "media1": media1, "s1": s1,
        "n2": n2, "media2": media2, "s2": s2,
        "sp": None if sp is None else float(sp),
        "varianzas_iguales": bool(varianzas_iguales),
    }
    return _armar("dos_grupos", estimador, 0.0, ee, t, nu, alfa, cola,
                  t_critico, p, rechaza, intervalo, detalle)


def prueba_pareada(rd, alfa, cola="dos"):
    # Una media sobre las diferencias, con mu0 = 0
    return _prueba_media(rd, 0.0, alfa, cola, "pareada")


# ---------- Bloque de prueba ----------

if __name__ == "__main__":
    r = {"n": 6, "media": 13.5, "s": 1.8708}
    r2 = {"n": 7, "media": 10.4286, "s": 1.7182}

    # Una media e intervalo
    res = prueba_una_media(r, 12, 0.05)
    print(res["t"], res["nu"], res["t_critico"], res["p"], res["rechaza"])
    print(intervalo_confianza(r, 0.05)["intervalo"])

    # Dos grupos: varianzas iguales y Welch
    res = prueba_dos_grupos(r, r2, 0.05)
    print(res["t"], res["nu"], res["t_critico"], res["rechaza"])
    res = prueba_dos_grupos(r, r2, 0.05, varianzas_iguales=False)
    print(res["t"], res["nu"], res["t_critico"], res["rechaza"])

    # Pareada
    antes = [70.0, 65.0, 80.0, 75.0, 68.0]
    despues = [66.0, 64.0, 76.0, 74.0, 65.0]
    dif = est.diferencias(antes, despues)
    res = prueba_pareada(est.resumen(dif), 0.05)
    print(dif)
    print(res["t"], res["nu"], res["t_critico"], res["rechaza"])
