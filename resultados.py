# Módulo 5 - Pasos explicados y gráfico
# Archivo: resultados.py

import distribucion as dist
import numpy as np
import matplotlib.pyplot as plt


CLAVES_OBLIGATORIAS = [
    "tipo", "estimador", "valor_h0", "ee", "t", "nu", "alfa", 
    "cola", "t_critico", "p", "rechaza", "intervalo", "detalle"
]

def validar_resultado(resultado):
    """Comprueba que el diccionario tenga las 13 claves obligatorias y un tipo válido."""
    if not isinstance(resultado, dict):
        raise ValueError("El resultado debe ser un diccionario.")
    for clave in CLAVES_OBLIGATORIAS:
        if clave not in resultado:
            raise ValueError(f"El resultado no contiene la clave obligatoria: '{clave}'")
    
    tipo_valido = resultado["tipo"]
    tipos_permitidos = ["intervalo", "una_media", "dos_grupos", "pareada"]
    if tipo_valido not in tipos_permitidos:
        raise ValueError(f"Tipo de resultado desconocido: '{tipo_valido}'")


def texto_pasos(resultado):
    """Convierte el diccionario resultado en un texto paso a paso detallado."""
    validar_resultado(resultado)
    
    tipo = resultado["tipo"]
    estimador = resultado["estimador"]
    valor_h0 = resultado["valor_h0"]
    ee = resultado["ee"]
    t = resultado["t"]
    nu = resultado["nu"]
    alfa = resultado["alfa"]
    cola = resultado["cola"]
    t_critico = resultado["t_critico"]
    p = resultado["p"]
    rechaza = resultado["rechaza"]
    intervalo = resultado["intervalo"]
    detalle = resultado["detalle"]
    
    lineas = []
    
    if tipo == "intervalo":
        n = detalle["n"]
        media = detalle["media"]
        s = detalle["s"]
        inferior, superior = intervalo
       
        tc_intervalo = (superior - inferior) / (2 * ee) if ee > 0 else 0.0
        
        lineas.append("=== PROCEDIMIENTO: INTERVALO DE CONFIANZA ===")
        lineas.append(f"Paso 1: Datos de la muestra -> n = {n}, Promedio = {media:.4f}, Desviación (S) = {s:.4f}")
        lineas.append(f"Paso 2: Error estándar (EE) = S / sqrt(n) = {s:.4f} / sqrt({n}) = {ee:.4f}")
        lineas.append(f"Paso 3: Grados de libertad (nu) = n - 1 = {n} - 1 = {nu:.1f}")
        lineas.append(f"Paso 4: Valor de la tabla (para alfa/2 = {alfa/2:.4f}) = {tc_intervalo:.4f}")
        lineas.append(f"Paso 5: Margen de error = valor de tabla * EE = {tc_intervalo:.4f} * {ee:.4f} = {(tc_intervalo * ee):.4f}")
        lineas.append(f"Paso 6: Intervalo de confianza al {(1 - alfa)*100:.1f}%: ({inferior:.4f}, {superior:.4f})")
        
    elif tipo in ["una_media", "pareada"]:
        n = detalle["n"]
        media = detalle["media"]
        s = detalle["s"]
        
        nombre_prueba = "Prueba de una media" if tipo == "una_media" else "Prueba de datos pareados"
        lineas.append(f"=== PROCEDIMIENTO: {nombre_prueba.upper()} ===")
        lineas.append(f"Paso 1: Datos -> n = {n}, Promedio = {media:.4f}, S = {s:.4f}")
        lineas.append(f"Paso 2: Error estándar (EE) = S / sqrt(n) = {s:.4f} / sqrt({n}) = {ee:.4f}")
        lineas.append(f"Paso 3: Estadístico t calculado = (Promedio - valor_h0) / EE = ({media:.4f} - {valor_h0:.4f}) / {ee:.4f} = {t:.4f}")
        lineas.append(f"Paso 4: Grados de libertad (nu) = n - 1 = {n} - 1 = {nu:.1f}")
        lineas.append(f"Paso 5: Valor de la tabla (t_crítico) con alfa = {alfa} y cola '{cola}' = {t_critico:.4f}")
        lineas.append(f"Paso 6: Comparación y decisión:")
        if cola == "dos":
            lineas.append(f"   - Se compara |t| ({abs(t):.4f}) con t_crítico ({t_critico:.4f}).")
        elif cola == "izq":
            lineas.append(f"   - Se compara t ({t:.4f}) con -t_crítico ({-t_critico:.4f}).")
        else:
            lineas.append(f"   - Se compara t ({t:.4f}) con t_crítico ({t_critico:.4f}).")
            
        lineas.append(f"Paso 7: Valor p (p-value) = {p:.4f}")
        lineas.append(f"Paso 8: Intervalo de confianza asociado = ({intervalo[0]:.4f}, {intervalo[1]:.4f})")
        
        lineas.append("\n--- CONCLUSIÓN ---")
        if rechaza:
            if cola == "dos":
                lineas.append(f"Se rechaza H0: hay evidencia de que la media es distinta de {valor_h0}.")
            elif cola == "izq":
                lineas.append(f"Se rechaza H0: hay evidencia de que la media es menor que {valor_h0}.")
            else:
                lineas.append(f"Se rechaza H0: hay evidencia de que la media es mayor que {valor_h0}.")
        else:
            lineas.append("No se rechaza H0: con estos datos no hay evidencia suficiente. Esto no prueba que H0 sea cierta.")

    elif tipo == "dos_grupos":
        n1 = detalle["n1"]
        media1 = detalle["media1"]
        s1 = detalle["s1"]
        n2 = detalle["n2"]
        media2 = detalle["media2"]
        s2 = detalle["s2"]
        sp = detalle["sp"]
        v_iguales = detalle["varianzas_iguales"]
        
        lineas.append("=== PROCEDIMIENTO: COMPARAR DOS GRUPOS INDEPENDIENTES ===")
        lineas.append(f"Paso 1: Grupo 1 -> n1 = {n1}, Media1 = {media1:.4f}, S1 = {s1:.4f}")
        lineas.append(f"Paso 1 (cont.): Grupo 2 -> n2 = {n2}, Media2 = {media2:.4f}, S2 = {s2:.4f}")
        lineas.append(f"Paso 2: Varianzas iguales = {v_iguales} (Sp = {sp if sp is None else f'{sp:.4f}'})")
        lineas.append(f"Paso 3: Estimador (diferencia de medias) = {estimador:.4f}")
        lineas.append(f"Paso 4: Error estándar (EE) = {ee:.4f}")
        lineas.append(f"Paso 5: Estadístico t calculado = {t:.4f}")
        lineas.append(f"Paso 6: Grados de libertad (nu) = {nu:.4f}")
        lineas.append(f"Paso 7: Valor de la tabla (t_crítico) con alfa = {alfa} y cola '{cola}' = {t_critico:.4f}")
        lineas.append(f"Paso 8: Valor p (p-value) = {p:.4f}")
        lineas.append(f"Paso 9: Intervalo de confianza para la diferencia = ({intervalo[0]:.4f}, {intervalo[1]:.4f})")
        
        lineas.append("\n--- CONCLUSIÓN ---")
        if rechaza:
            lineas.append("Se rechaza H0: las medias son distintas.")
        else:
            lineas.append("No se rechaza H0: con estos datos no hay evidencia suficiente. Esto no prueba que H0 sea cierta.")

    return "\n".join(lineas)


def crear_grafico(resultado):
    """Crea y devuelve la figura de matplotlib con la curva t, la normal, t calculado y zonas de rechazo."""
    validar_resultado(resultado)
    
    tipo = resultado["tipo"]
    nu = resultado["nu"]
    t = resultado["t"]
    t_critico = resultado["t_critico"]
    cola = resultado["cola"]
    
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # Puntos de la curva t y curva normal estándar
    x, y_t = dist.puntos_curva_t(nu)
    _, y_norm = dist.puntos_normal()
    
    ax.plot(x, y_t, label=f"Distribución t (nu={nu:.2f})", color="blue", linewidth=2)
    ax.plot(x, y_norm, label="Distribución Normal estándar", color="gray", linestyle="--", alpha=0.7)
    
    if tipo == "intervalo":
        ax.axvline(-t_critico, color="orange", linestyle=":", label=f"-t crítico: {-t_critico:.4f}")
        ax.axvline(t_critico, color="orange", linestyle=":", label=f"+t crítico: {t_critico:.4f}")
    else:
        if cola == "dos":
            ax.axvline(-t_critico, color="red", linestyle="--", label=f"-t crítico: {-t_critico:.4f}")
            ax.axvline(t_critico, color="red", linestyle="--", label=f"+t crítico: {t_critico:.4f}")
            ax.fill_between(x, y_t, where=(x <= -t_critico) | (x >= t_critico), color="red", alpha=0.3, label="Zona de rechazo")
        elif cola == "izq":
            ax.axvline(-t_critico, color="red", linestyle="--", label=f"-t crítico: {-t_critico:.4f}")
            ax.fill_between(x, y_t, where=(x <= -t_critico), color="red", alpha=0.3, label="Zona de rechazo")
        elif cola == "der":
            ax.axvline(t_critico, color="red", linestyle="--", label=f"t crítico: {t_critico:.4f}")
            ax.fill_between(x, y_t, where=(x >= t_critico), color="red", alpha=0.3, label="Zona de rechazo")
            
        if t is not None:
            ax.axvline(t, color="green", linestyle="-", linewidth=2, label=f"t calculado: {t:.4f}")

    ax.set_title(f"Gráfico Estadístico - Tipo: {tipo.upper()}", fontsize=12, fontweight='bold')
    ax.set_xlabel("Valor t", fontsize=10)
    ax.set_ylabel("Densidad de probabilidad", fontsize=10)
    ax.legend(loc="upper right", fontsize=8)
    ax.grid(True, linestyle=":", alpha=0.5)
    
    plt.tight_layout()
    return fig


def _num_nu(nu):
    # Entero si no tiene decimales (una media, pareada, dos grupos iguales);
    # con decimales si es Welch
    return str(int(nu)) if float(nu).is_integer() else f"{nu:.4f}"


def _par(x):
    # Número con 4 decimales; entre paréntesis si es negativo (evita "--")
    return f"{x:.4f}" if x >= 0 else f"({x:.4f})"


def _lineas_latex(resultado):
    """Lista de (texto, alto en pulgadas, negrita) con los pasos en LaTeX."""
    tipo = resultado["tipo"]
    estimador = resultado["estimador"]
    valor_h0 = resultado["valor_h0"]
    ee = resultado["ee"]
    t = resultado["t"]
    nu = resultado["nu"]
    alfa = resultado["alfa"]
    cola = resultado["cola"]
    t_critico = resultado["t_critico"]
    p = resultado["p"]
    rechaza = resultado["rechaza"]
    inferior, superior = resultado["intervalo"]
    d = resultado["detalle"]
    nu_t = _num_nu(nu)
    # Valor de tabla del intervalo (siempre alfa/2), sin pedirlo a distribucion.py
    tc_int = (superior - inferior) / (2 * ee) if ee > 0 else 0.0

    L = []

    def add(texto, alto=0.30, negrita=False):
        L.append((texto, alto, negrita))

    def pasos_finales(k, simbolo):
        # Valor de tabla, comparación, valor p e intervalo (pasos k a k+3)
        if cola == "dos":
            nombre = "dos colas"
            tabla = rf"$t_{{\alpha/2,\,\nu}}={t_critico:.4f}$"
            rel = ">" if rechaza else r"\leq"
            comp = rf"$|t|={abs(t):.4f}\ {rel}\ t_{{\alpha/2,\,\nu}}={t_critico:.4f}$"
            valor_p = rf"$p=2\cdot P(T_{{\nu}}>|t|)={p:.4f}$"
        elif cola == "izq":
            nombre = "cola izquierda"
            tabla = rf"$t_{{\alpha,\,\nu}}={t_critico:.4f}$"
            rel = "<" if rechaza else r"\geq"
            comp = rf"$t={t:.4f}\ {rel}\ -t_{{\alpha,\,\nu}}={-t_critico:.4f}$"
            valor_p = rf"$p=P(T_{{\nu}}<t)={p:.4f}$"
        else:
            nombre = "cola derecha"
            tabla = rf"$t_{{\alpha,\,\nu}}={t_critico:.4f}$"
            rel = ">" if rechaza else r"\leq"
            comp = rf"$t={t:.4f}\ {rel}\ t_{{\alpha,\,\nu}}={t_critico:.4f}$"
            valor_p = rf"$p=P(T_{{\nu}}>t)={p:.4f}$"
        add(rf"Paso {k}: Valor de la tabla ($\alpha={alfa:g}$, {nombre}):")
        add("      " + tabla)
        add(f"Paso {k + 1}: Comparación y decisión:")
        add("      " + comp)
        add(f"Paso {k + 2}: Valor p:")
        add("      " + valor_p)
        add(f"Paso {k + 3}: Intervalo de confianza del {(1 - alfa) * 100:g}%:")
        add(rf"      {simbolo}$\pm t_{{\alpha/2,\,\nu}}\cdot EE={estimador:.4f}\pm {tc_int:.4f}\cdot {ee:.4f}$", 0.34)
        add(rf"      $({inferior:.4f};\ {superior:.4f})$")

    if tipo == "intervalo":
        add("PROCEDIMIENTO: INTERVALO DE CONFIANZA", 0.38, True)
        add(rf"Paso 1: Datos: $n={d['n']},\ \bar{{x}}={d['media']:.4f},\ S={d['s']:.4f}$")
        add("Paso 2: Error estándar:")
        add(rf"      $EE=\dfrac{{S}}{{\sqrt{{n}}}}=\dfrac{{{d['s']:.4f}}}{{\sqrt{{{d['n']}}}}}={ee:.4f}$", 0.62)
        add("Paso 3: Grados de libertad:")
        add(rf"      $\nu=n-1={d['n']}-1={nu_t}$")
        add(rf"Paso 4: Valor de la tabla ($\alpha/2={alfa / 2:.4f}$): $t_{{\alpha/2,\,\nu}}={tc_int:.4f}$")
        add("Paso 5: Margen de error:")
        add(rf"      $E=t_{{\alpha/2,\,\nu}}\cdot EE={tc_int:.4f}\cdot {ee:.4f}={tc_int * ee:.4f}$")
        add(f"Paso 6: Intervalo de confianza del {(1 - alfa) * 100:g}%:")
        add(rf"      $\bar{{x}}\pm E={d['media']:.4f}\pm {tc_int * ee:.4f}$")
        add(rf"      $({inferior:.4f};\ {superior:.4f})$")
        return L

    if tipo in ("una_media", "pareada"):
        if tipo == "una_media":
            add("PROCEDIMIENTO: PRUEBA DE UNA MEDIA", 0.38, True)
            sujeto = "la media"
            datos = "Datos"
        else:
            add("PROCEDIMIENTO: PRUEBA DE DATOS PAREADOS", 0.38, True)
            sujeto = "la media de las diferencias"
            datos = "Datos (diferencias antes - después)"
        add(rf"Paso 1: {datos}: $n={d['n']},\ \bar{{x}}={d['media']:.4f},\ S={d['s']:.4f}$")
        add("Paso 2: Error estándar:")
        add(rf"      $EE=\dfrac{{S}}{{\sqrt{{n}}}}=\dfrac{{{d['s']:.4f}}}{{\sqrt{{{d['n']}}}}}={ee:.4f}$", 0.62)
        add("Paso 3: Estadístico t:")
        add(rf"      $t=\dfrac{{\bar{{x}}-\mu_0}}{{EE}}=\dfrac{{{d['media']:.4f}-{_par(valor_h0)}}}{{{ee:.4f}}}={t:.4f}$", 0.62)
        add("Paso 4: Grados de libertad:")
        add(rf"      $\nu=n-1={d['n']}-1={nu_t}$")
        pasos_finales(5, r"$\bar{x}$")
        # Conclusión
        add("", 0.12)
        add("CONCLUSIÓN", 0.34, True)
        h0 = f"{valor_h0:g}"
        if rechaza:
            if cola == "dos":
                add(rf"Se rechaza $H_0$: hay evidencia de que {sujeto} es distinta de ${h0}$.")
            elif cola == "izq":
                add(rf"Se rechaza $H_0$: hay evidencia de que {sujeto} es menor que ${h0}$.")
            else:
                add(rf"Se rechaza $H_0$: hay evidencia de que {sujeto} es mayor que ${h0}$.")
        else:
            add(r"No se rechaza $H_0$: con estos datos no hay evidencia suficiente.")
            add(r"Esto no prueba que $H_0$ sea cierta.")
        return L

    # dos_grupos
    sp = d["sp"]
    add("PROCEDIMIENTO: COMPARAR DOS GRUPOS INDEPENDIENTES", 0.38, True)
    add(rf"Paso 1: Grupo 1: $n_1={d['n1']},\ \bar{{x}}_1={d['media1']:.4f},\ S_1={d['s1']:.4f}$")
    add(rf"            Grupo 2: $n_2={d['n2']},\ \bar{{x}}_2={d['media2']:.4f},\ S_2={d['s2']:.4f}$")
    add("Paso 2: Diferencia de medias:")
    add(rf"      $\bar{{x}}_1-\bar{{x}}_2={d['media1']:.4f}-{_par(d['media2'])}={estimador:.4f}$")
    if sp is not None:
        add("Paso 3: Varianzas iguales. Desviación combinada y error estándar:")
        add(r"      $S_p=\sqrt{\dfrac{(n_1-1)S_1^2+(n_2-1)S_2^2}{n_1+n_2-2}}$", 0.70)
        add(rf"      $S_p=\sqrt{{\dfrac{{({d['n1'] - 1})({d['s1']:.4f})^2+({d['n2'] - 1})({d['s2']:.4f})^2}}{{{d['n1']}+{d['n2']}-2}}}}={sp:.4f}$", 0.70)
        add(rf"      $EE=S_p\sqrt{{\dfrac{{1}}{{n_1}}+\dfrac{{1}}{{n_2}}}}={sp:.4f}\sqrt{{\dfrac{{1}}{{{d['n1']}}}+\dfrac{{1}}{{{d['n2']}}}}}={ee:.4f}$", 0.70)
    else:
        a = d["s1"] ** 2 / d["n1"]
        b = d["s2"] ** 2 / d["n2"]
        add("Paso 3: Varianzas distintas (Welch). Error estándar:")
        add(r"      $a=\dfrac{S_1^2}{n_1},\ \ b=\dfrac{S_2^2}{n_2}$", 0.62)
        add(rf"      $a={a:.4f},\ \ b={b:.4f}$")
        add(rf"      $EE=\sqrt{{a+b}}=\sqrt{{{a:.4f}+{b:.4f}}}={ee:.4f}$")
    add("Paso 4: Estadístico t:")
    add(rf"      $t=\dfrac{{\bar{{x}}_1-\bar{{x}}_2}}{{EE}}=\dfrac{{{estimador:.4f}}}{{{ee:.4f}}}={t:.4f}$", 0.62)
    add("Paso 5: Grados de libertad:")
    if sp is not None:
        add(rf"      $\nu=n_1+n_2-2={d['n1']}+{d['n2']}-2={nu_t}$")
    else:
        add(r"      $\nu=\dfrac{(a+b)^2}{\dfrac{a^2}{n_1-1}+\dfrac{b^2}{n_2-1}}$" + rf"$={nu_t}$", 0.80)
    pasos_finales(6, r"$\bar{x}_1-\bar{x}_2$")
    # Conclusión
    add("", 0.12)
    add("CONCLUSIÓN", 0.34, True)
    if rechaza:
        if cola == "dos":
            add(r"Se rechaza $H_0$: hay evidencia de que las medias son distintas.")
        elif cola == "izq":
            add(r"Se rechaza $H_0$: hay evidencia de que la media del grupo 1")
            add(r"es menor que la del grupo 2.")
        else:
            add(r"Se rechaza $H_0$: hay evidencia de que la media del grupo 1")
            add(r"es mayor que la del grupo 2.")
    else:
        add(r"No se rechaza $H_0$: con estos datos no hay evidencia suficiente.")
        add(r"Esto no prueba que $H_0$ sea cierta.")
    return L


def crear_figura_pasos(resultado):
    """Crea y devuelve la figura de matplotlib con los pasos escritos en LaTeX.
    No la muestra (sin plt.show()) ni usa print()."""
    validar_resultado(resultado)
    lineas = _lineas_latex(resultado)
    margen = 0.15
    alto_total = sum(alto for _, alto, _ in lineas) + 2 * margen
    fig = plt.figure(figsize=(6, alto_total))
    y = alto_total - margen
    for texto, alto, negrita in lineas:
        fig.text(0.02, y / alto_total, texto, ha="left", va="top", fontsize=10,
                 fontweight="bold" if negrita else "normal")
        y -= alto
    return fig


if __name__ == "__main__":
    resultado_prueba = {
        "tipo": "una_media",
        "estimador": 13.5,
        "valor_h0": 12.0,
        "ee": 0.7638,
        "t": 1.9640,
        "nu": 5.0,
        "alfa": 0.05,
        "cola": "dos",
        "t_critico": 2.5706,
        "p": 0.1067,
        "rechaza": False,
        "intervalo": (11.5367, 15.4633),
        "detalle": {"n": 6, "media": 13.5, "s": 1.8708}
    }
    
    print("--- PROBANDO TEXTO DE PASOS ---")
    print(texto_pasos(resultado_prueba))
    
    print("\n--- PROBANDO GRÁFICO ---")
    figura = crear_grafico(resultado_prueba)
    crear_figura_pasos(resultado_prueba)
    plt.show()