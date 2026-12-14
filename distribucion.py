# Kevin Oscar Sandoval Calderon
# Modulo 3: Distribucion T-Student

import numpy as np
import scipy.stats as sp


def _validar_grados_libertad(nu):
    if nu <= 0:
        raise ValueError("Los grados de libertad (nu) deben ser mayores a 0.")


def valor_critico(nu, alfa, cola="dos"):
    _validar_grados_libertad(nu)
    if alfa <= 0 or alfa >= 1:
        raise ValueError("El nivel de significancia (alfa) debe estar entre 0 y 1.")

    if cola == "dos":
        probabilidad = 1 - (alfa / 2)
    elif cola in ("izq", "der"):
        probabilidad = 1 - alfa
    else:
        raise ValueError("La cola debe ser 'dos', 'izq' o 'der'.")

    return float(sp.t.ppf(probabilidad, nu))


def valor_p(t_calculado, nu, cola="dos"):
    _validar_grados_libertad(nu)

    if cola == "dos":
        p = sp.t.sf(abs(t_calculado), nu) * 2
    elif cola == "der":
        p = sp.t.sf(t_calculado, nu)
    elif cola == "izq":
        p = sp.t.cdf(t_calculado, nu)
    else:
        raise ValueError("La cola debe ser 'dos', 'izq' o 'der'.")

    return float(p)


def puntos_curva_t(nu):
    _validar_grados_libertad(nu)
    eje_x = np.linspace(-5, 5, 400)
    eje_y = sp.t.pdf(eje_x, nu)
    return eje_x, eje_y


def puntos_normal():
    eje_x = np.linspace(-5, 5, 400)
    eje_y = sp.norm.pdf(eje_x)
    return eje_x, eje_y


def propiedades_teoricas(nu):
    _validar_grados_libertad(nu)
    esperanza = 0.0 if nu > 1 else None
    varianza = float(nu / (nu - 2)) if nu > 2 else None
    moda = 0.0
    return esperanza, varianza, moda


def funcion_densidad(x, nu):
    _validar_grados_libertad(nu)
    return float(sp.t.pdf(x, nu))


def probabilidad_acumulada(x, nu):
    _validar_grados_libertad(nu)
    return float(sp.t.cdf(x, nu))


if __name__ == "__main__":
    print("--- Modulo 3: Distribucion T-Student ---")

    alfa_prueba = 0.05
    nu_prueba = 4
    t_prueba = 1.414

    print(f"1. Valor de tabla (2 colas): {valor_critico(nu_prueba, alfa_prueba):.3f}")
    print(f"   Valor de tabla (cola derecha): {valor_critico(nu_prueba, alfa_prueba, 'der'):.3f}")
    print(f"2. Valor p (2 colas): {valor_p(t_prueba, nu_prueba):.4f}")

    x_graf, y_graf = puntos_curva_t(nu_prueba)
    print(f"3. Puntos generados para grafica: {len(x_graf)}")

    esperanza, varianza, moda = propiedades_teoricas(nu_prueba)
    print(f"\n-- Propiedades Teoricas (nu={nu_prueba}) --")
    print(f"Esperanza E(X): {esperanza}")
    print(f"Varianza Var(X): {varianza}")
    print(f"Moda: {moda}")

    print(f"\n-- Calculos Puntuales --")
    print(f"Densidad en x=0: {funcion_densidad(0, nu_prueba):.4f}")
    print(f"Probabilidad acumulada hasta x={t_prueba}: {probabilidad_acumulada(t_prueba, nu_prueba):.4f}")

    muestra = np.round(sp.t.rvs(nu_prueba, size=5), 2).tolist()
    print(f"\nMuestra aleatoria de prueba: {muestra}")