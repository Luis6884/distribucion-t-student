import streamlit as st
import matplotlib.pyplot as plt

import datos as dat
import estadistica as est
import pruebas as pru
import resultados as rsl

# ==============================================================================
# CONFIGURACIÓN DE PÁGINA Y ESTILOS CSS
# ==============================================================================
st.set_page_config(
    page_title="Distribución t de Student",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    /* Forzar fondo azul marino profundo en toda la aplicación */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #0a192f !important;
        color: #f8fafc !important;
    }

    /* Ajustes generales de espaciado */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1250px;
    }

    /* Banner superior en azul marino sólido sin degradados */
    .hero-banner {
        background-color: #112240;
        padding: 1.8rem 2rem;
        border-radius: 16px;
        color: #f8fafc;
        margin-bottom: 1.5rem;
        border: 1px solid #233554;
        box-shadow: 0 8px 20px rgba(2, 12, 27, 0.5);
    }
    .hero-banner h1 {
        color: #64ffda !important;
        margin: 0;
        font-size: 2.1rem;
        font-weight: 800;
    }
    .hero-banner p {
        color: #ccd6f6;
        margin-top: 0.4rem;
        margin-bottom: 0;
        font-size: 1.05rem;
    }

    /* Contenedores (tarjetas de Configuración, Datos y Resultados) */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px !important;
        border: 1px solid #233554 !important;
        background-color: #112240 !important;
        box-shadow: 0 6px 18px rgba(2, 12, 27, 0.4);
    }

    /* Tarjetas de métricas */
    div[data-testid="stMetric"] {
        background-color: #0a192f;
        border: 1px solid #233554;
        padding: 0.9rem 1rem;
        border-radius: 12px;
        transition: transform 0.15s ease, border-color 0.15s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        border-color: #64ffda;
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.85rem !important;
        color: #8892b0 !important;
    }
    div[data-testid="stMetricValue"] {
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        color: #64ffda !important;
    }

    /* Botón principal sólido y llamativo */
    button[kind="primary"] {
        background-color: #2563eb !important;
        border: 1px solid #3b82f6 !important;
        color: #ffffff !important;
        border-radius: 10px;
        padding: 0.65rem 1rem;
        font-weight: 700;
        font-size: 1.05rem;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
        transition: all 0.2s ease;
    }
    button[kind="primary"]:hover {
        background-color: #1d4ed8 !important;
        border-color: #64ffda !important;
        transform: translateY(-1px);
    }

    /* Pestañas */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        padding: 10px 20px;
        font-weight: 600;
        color: #8892b0;
    }
    .stTabs [aria-selected="true"] {
        color: #64ffda !important;
    }
    .stTabs [data-baseweb="tab-highlight"] {
        background-color: #64ffda !important;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# ENCABEZADO
# ==============================================================================
st.markdown("""
<div class="hero-banner">
    <h1> Distribución t de Student</h1>
    <p>Calculadora estadística interactiva con resolución paso a paso, visualización de áreas críticas y guía teórica.</p>
</div>
""", unsafe_allow_html=True)

tab_calculadora, tab_teoria = st.tabs(["🧮 Calculadora Interactiva", "📖 Teoría y Fórmulas"])

# ==============================================================================
# PESTAÑA 1: CALCULADORA INTERACTIVA
# ==============================================================================
with tab_calculadora:
    col_izq, col_der = st.columns([1, 1.35], gap="large")

    with col_izq:
        with st.container(border=True):
            st.markdown("### ⚙️ 1. Configuración")

            tipo_label = st.selectbox(
                "¿Qué análisis deseas realizar?",
                [
                    "Intervalo de confianza",
                    "Prueba de una media",
                    "Comparar dos grupos",
                    "Datos pareados",
                ]
            )

            tipos_map = {
                "Intervalo de confianza": "intervalo",
                "Prueba de una media": "una_media",
                "Comparar dos grupos": "dos_grupos",
                "Datos pareados": "pareada",
            }
            tipo = tipos_map[tipo_label]

            modo_label = st.radio(
                "Formato de entrada:",
                ["Datos sueltos", "Resumen (n, promedio, S)"],
                horizontal=True
            )
            sueltos = (modo_label == "Datos sueltos")

            st.markdown("**Nivel de significancia (α)**")
            alfa_opcion = st.radio(
                "Selecciona α",
                ["0.01 (99%)", "0.05 (95%)", "0.10 (90%)", "Otro"],
                index=1,
                horizontal=True,
                label_visibility="collapsed"
            )

            if alfa_opcion == "Otro":
                alfa_str = st.text_input("Ingresa valor personalizado de α:", value="0.05")
            else:
                alfa_str = alfa_opcion.split(" ")[0]

            if tipo != "intervalo":
                cola_label = st.selectbox(
                    "Hipótesis alternativa (Tipo de cola)",
                    [
                        "Dos colas (≠)",
                        "Cola izquierda (<)",
                        "Cola derecha (>)"
                    ]
                )
                colas_map = {
                    "Dos colas (≠)": "dos",
                    "Cola izquierda (<)": "izq",
                    "Cola derecha (>)": "der"
                }
                cola = colas_map[cola_label]
            else:
                cola = "dos"
                st.caption("ℹ️ Los intervalos de confianza trabajan siempre a dos colas (α/2).")

            if tipo == "una_media":
                mu0_str = st.text_input("Valor hipotético (μ₀)", value="12")

            varianzas_iguales = True
            if tipo == "dos_grupos":
                varianzas_iguales = st.toggle("Asumir varianzas poblacionales iguales (Sp)", value=True)

        with st.container(border=True):
            c_tit, c_ej = st.columns([1.2, 1])
            with c_tit:
                st.markdown("### 📝 2. Datos")
            with c_ej:
                usar_ejemplo = st.toggle("Usar ejemplo", value=False)

            def bloque_datos(titulo, ejemplo_lista, ejemplo_resumen, key_prefix):
                st.markdown(f"**{titulo}**")
                if sueltos:
                    val_def = ejemplo_lista if usar_ejemplo else ""
                    txt = st.text_area(
                        "Valores separados por coma, espacio o salto de línea (acepta fracciones como 1/2):",
                        value=val_def,
                        height=90,
                        placeholder="Ej: 12, 15, 11, 14, 13, 16",
                        key=f"{key_prefix}_txt"
                    )
                    if txt.strip():
                        try:
                            nums = dat.leer_numeros(txt)
                            st.caption(f"✅ {len(nums)} datos detectados")
                        except Exception:
                            st.caption("⚠️ Revisa el formato de los números ingresados")
                    return txt
                else:
                    col_n, col_m, col_s = st.columns(3)
                    with col_n:
                        n_val = st.text_input("Tamaño (n)", value=str(ejemplo_resumen[0]) if usar_ejemplo else "", placeholder="Ej: 6", key=f"{key_prefix}_n")
                    with col_m:
                        m_val = st.text_input("Media (x̄)", value=str(ejemplo_resumen[1]) if usar_ejemplo else "", placeholder="Ej: 13.5", key=f"{key_prefix}_m")
                    with col_s:
                        s_val = st.text_input("Desv. (S)", value=str(ejemplo_resumen[2]) if usar_ejemplo else "", placeholder="Ej: 1.87", key=f"{key_prefix}_s")
                    return (n_val, m_val, s_val)

            if tipo in ("intervalo", "una_media"):
                entrada1 = bloque_datos("Datos de la muestra", "12, 15, 11, 14, 13, 16", (6, 13.5, 1.8708), "g1")
            elif tipo == "dos_grupos":
                entrada1 = bloque_datos("Grupo 1", "12, 15, 11, 14, 13, 16", (6, 13.5, 1.8708), "g1")
                st.divider()
                entrada2 = bloque_datos("Grupo 2", "10, 11, 9, 12, 10, 8, 13", (7, 10.4286, 1.7182), "g2")
            else:
                if sueltos:
                    entrada1 = bloque_datos("Medición: Antes", "70, 65, 80, 75, 68", (5, 71.6, 5.9414), "g1")
                    st.divider()
                    entrada2 = bloque_datos("Medición: Después", "66, 64, 76, 74, 65", (5, 69.0, 5.5678), "g2")
                else:
                    entrada1 = bloque_datos("Resumen de diferencias (Antes - Después)", "", (5, 2.6, 1.1402), "g1")

            st.write("")
            calcular_btn = st.button("🚀 Calcular resultado", type="primary", use_container_width=True)

    with col_der:
        with st.container(border=True):
            st.markdown("### 📈 Resultados y Gráfica")

            def obtener_resumen(entrada, etiqueta):
                if sueltos:
                    try:
                        lista = dat.validar_muestra(dat.leer_numeros(entrada))
                        return est.resumen(lista)
                    except ValueError as e:
                        raise ValueError(f"{etiqueta}: {e}")
                else:
                    n_s, m_s, s_s = entrada
                    try:
                        n = dat.leer_numero(n_s)
                        media = dat.leer_numero(m_s)
                        s = dat.leer_numero(s_s)
                        return dat.validar_resumen(n, media, s)
                    except ValueError as e:
                        raise ValueError(f"{etiqueta}: {e}")

            if calcular_btn:
                try:
                    alfa = dat.validar_alfa(dat.leer_numero(alfa_str))

                    if tipo == "intervalo":
                        r = obtener_resumen(entrada1, "Datos")
                        res = pru.intervalo_confianza(r, alfa)

                    elif tipo == "una_media":
                        r = obtener_resumen(entrada1, "Datos")
                        mu0 = dat.leer_numero(mu0_str)
                        res = pru.prueba_una_media(r, mu0, alfa, cola)

                    elif tipo == "dos_grupos":
                        r1 = obtener_resumen(entrada1, "Grupo 1")
                        r2 = obtener_resumen(entrada2, "Grupo 2")
                        res = pru.prueba_dos_grupos(r1, r2, alfa, cola, varianzas_iguales)

                    else:
                        if sueltos:
                            try:
                                antes = dat.validar_muestra(dat.leer_numeros(entrada1))
                            except ValueError as e:
                                raise ValueError(f"Antes: {e}")
                            try:
                                despues = dat.validar_muestra(dat.leer_numeros(entrada2))
                            except ValueError as e:
                                raise ValueError(f"Después: {e}")
                            if len(antes) != len(despues):
                                raise ValueError("Antes y Después deben tener la misma cantidad de datos.")
                            rd = est.resumen(est.diferencias(antes, despues))
                        else:
                            rd = obtener_resumen(entrada1, "Diferencias")
                        res = pru.prueba_pareada(rd, alfa, cola)

                    # Métricas principales en tarjetas
                    if tipo == "intervalo":
                        m1, m2, m3 = st.columns(3)
                        m1.metric("Media muestral", f"{res['estimador']:.4f}")
                        m2.metric("t crítico (α/2)", f"±{res['t_critico']:.4f}")
                        m3.metric("Grados libertad (ν)", f"{res['nu']:g}")
                        st.write("")
                        st.success(f"🎯 **Intervalo de confianza ({(1-alfa)*100:g}%):**  `({res['intervalo'][0]:.4f}  ,  {res['intervalo'][1]:.4f})`")
                    else:
                        m1, m2, m3, m4 = st.columns(4)
                        m1.metric("Estadístico t", f"{res['t']:.4f}")
                        m2.metric("t crítico", f"{res['t_critico']:.4f}")
                        m3.metric("Valor p", f"{res['p']:.4f}")
                        m4.metric("Grados libertad (ν)", f"{res['nu']:.2f}".rstrip("0").rstrip("."))
                        st.write("")
                        if res["rechaza"]:
                            st.error("🚨 **Decisión:** Se rechaza la hipótesis nula ($H_0$). Existe evidencia estadísticamente significativa.")
                        else:
                            st.info("✅ **Decisión:** No se rechaza la hipótesis nula ($H_0$). No hay evidencia suficiente para rechazarla.")

                    # Gráfico desde resultados.py
                    fig = rsl.crear_grafico(res)
                    st.pyplot(fig, use_container_width=True)
                    plt.close(fig)

                    # Procedimiento paso a paso
                    with st.expander("📋 Ver procedimiento paso a paso", expanded=True):
                        pasos_texto = rsl.texto_pasos(res)
                        st.code(pasos_texto, language="text")
                        st.download_button(
                            label="⬇️ Descargar procedimiento (.txt)",
                            data=pasos_texto,
                            file_name="procedimiento_t_student.txt",
                            mime="text/plain"
                        )

                except ValueError as err:
                    st.error(f"⚠️ **Error en los datos:** {err}")
            else:
                st.markdown("""
                <div style="text-align: center; padding: 3.5rem 1.5rem; opacity: 0.85;">
                    <div style="font-size: 3.2rem; margin-bottom: 0.5rem;">📉</div>
                    <h4 style="margin-bottom: 0.5rem; color: #64ffda;">Listo para calcular</h4>
                    <p style="font-size: 0.95rem; max-width: 420px; margin: 0 auto; color: #cbd5e1;">
                        Configura los parámetros a la izquierda, ingresa tus datos (o activa el interruptor <b>Usar ejemplo</b>) y presiona <b>Calcular resultado</b>.
                    </p>
                </div>
                """, unsafe_allow_html=True)

# ==============================================================================
# PESTAÑA 2: TEORÍA Y FÓRMULAS
# ==============================================================================
with tab_teoria:
    with st.container(border=True):
        st.subheader("¿Qué es y para qué sirve la distribución t de Student?")
        st.markdown(
            "La **distribución $t$ de Student** es una distribución de probabilidad continua que surge "
            "al estimar la media de una población normalmente distribuida cuando **el tamaño de la muestra es pequeño ($n < 30$)** "
            "y **se desconoce la desviación estándar poblacional ($\\sigma$)**, teniendo que estimarla mediante la desviación muestral ($S$)."
        )
        st.markdown(
            "A diferencia de la distribución Normal estándar ($Z$), la curva $t$ tiene **colas más pesadas** "
            "(mayor dispersión), lo que refleja la incertidumbre adicional de estimar $\\sigma$ a partir de pocos datos. "
            "A medida que aumentan los grados de libertad ($\\nu$), la distribución $t$ converge hacia la Normal estándar."
        )

    with st.container(border=True):
        st.subheader("1. Función de densidad de probabilidad")
        st.latex(r"f(t) = \frac{\Gamma\left(\frac{\nu+1}{2}\right)}{\sqrt{\nu\pi}\,\Gamma\left(\frac{\nu}{2}\right)} \left(1 + \frac{t^2}{\nu}\right)^{-\frac{\nu+1}{2}}")
        st.caption("Donde $\\nu$ representa los grados de libertad y $\\Gamma$ es la función Gamma.")

    st.subheader("2. Fórmulas implementadas en la calculadora")

    col_f1, col_f2 = st.columns(2, gap="medium")
    with col_f1:
        with st.container(border=True):
            st.markdown("#### Intervalo de confianza para la media")
            st.latex(r"\bar{x} \pm t_{\alpha/2,\,\nu} \cdot \frac{S}{\sqrt{n}}, \quad \nu = n - 1")

        with st.container(border=True):
            st.markdown("#### Prueba de hipótesis para una media")
            st.latex(r"t = \frac{\bar{x} - \mu_0}{S / \sqrt{n}}, \quad \nu = n - 1")

        with st.container(border=True):
            st.markdown("#### Prueba para datos pareados (antes - después)")
            st.latex(r"t = \frac{\bar{d}}{S_d / \sqrt{n}}, \quad \nu = n - 1")

    with col_f2:
        with st.container(border=True):
            st.markdown("#### Dos grupos independientes (varianzas iguales)")
            st.latex(r"S_p = \sqrt{\frac{(n_1-1)S_1^2 + (n_2-1)S_2^2}{n_1+n_2-2}}")
            st.latex(r"t = \frac{\bar{x}_1 - \bar{x}_2}{S_p \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}, \quad \nu = n_1 + n_2 - 2")

        with st.container(border=True):
            st.markdown("#### Dos grupos independientes (varianzas distintas - Welch)")
            st.latex(r"t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\frac{S_1^2}{n_1} + \frac{S_2^2}{n_2}}}, \quad \nu = \frac{\left(\frac{S_1^2}{n_1}+\frac{S_2^2}{n_2}\right)^2}{\frac{(S_1^2/n_1)^2}{n_1-1}+\frac{(S_2^2/n_2)^2}{n_2-1}}")