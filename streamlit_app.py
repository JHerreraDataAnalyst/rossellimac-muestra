"""
Rossellimac — prueba visual de la muestra (una sola vez).

Arranque local:
    pip install -r requirements.txt
    streamlit run streamlit_app.py

En Streamlit Community Cloud el archivo principal es streamlit_app.py.
La URL que crea Streamlit es pública: quien tenga el enlace ve estas cifras.
"""

from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="Rossellimac · muestra",
    page_icon="▦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Cifras medidas (PM-2 / MUESTRA_COBERTURA, muestra de 2024) y anclajes de la
# ampliación ya cerrada con Isabel el 10/12/2026. Entre los dos anclajes el
# porcentaje se reparte por igual: el canon de cada factura nueva no está en
# esta prueba. Pasado el anclaje, el porcentaje no se mueve.
POB = {
    "compras": {"2023": 215_568.26, "2024": 322_183.61},
    "ventas": {"2023": 223_316.40, "2024": 311_909.99},
}

HOY_C = [
    ("Esprinet", "R024046887", 2024, 23756.25),
    ("Esprinet", "R024039138", 2024, 3731.25),
    ("Esprinet", "R024032786", 2024, 2362.50),
    ("Esprinet", "R024083139", 2024, 1412.45),
    ("Esprinet", "R024065753", 2024, 799.50),
    ("TD Synnex", "8264808771", 2024, 942.50),
    ("TD Synnex", "8208462472", 2024, 746.20),
    ("TD Synnex", "8207912175", 2024, 565.93),
    ("TD Synnex", "8266935505", 2024, 354.25),
    ("TD Synnex", "8266935407", 2024, 289.25),
]
HOY_V = [
    ("ISP", "12055", 2024, 1575.00),
    ("ISP", "12118", 2024, 799.50),
    ("ISP", "12099", 2024, 675.00),
    ("ISP", "11381", 2024, 643.50),
    ("ISP", "13179", 2024, 558.01),
    ("ISP", "12008", 2024, 551.25),
    ("ISP", "11760", 2024, 547.50),
    ("ISP", "11036", 2024, 565.93),
    ("ISP", "11373", 2024, 536.50),
    ("ISP", "12078", 2024, 510.00),
    ("ISP", "12320", 2024, 130.00),
    ("ISP", "11576", 2024, 94.25),
    ("ISP", "11903", 2024, 55.25),
    ("ISP", "13090", 2024, 42.64),
    ("ISP", "11989", 2024, 31.98),
    ("ISP", "12551", 2024, 5.33),
    ("ISP", "12144", 2024, 3.25),
]

# Las 29 del correo del 10/12. Orden: primero el hueco (2023), luego el resto.
AMP_C = [
    ("Esprinet", "R023008689", 2023, False),
    ("Esprinet", "R023010631", 2023, False),
    ("Esprinet", "R023056538", 2023, False),
    ("Esprinet", "R023055508", 2023, False),
    ("TD Synnex", "8199863822", 2023, False),
    ("TD Synnex", "8197092614", 2023, False),
    ("TD Synnex", "8202693696", 2023, False),
    ("TD Synnex", "8202847511", 2023, False),
]
AMP_V = [
    ("ISP", "10231", 2023, False, "SACSE"),
    ("ISP", "10474", 2023, False, "Comerciantes Cordobeses"),
    ("ISP", "9719", 2023, False, "Divelsa"),
    ("ISP", "10463", 2023, False, "Globomatik"),
    ("ISP", "9737", 2023, False, "Factor Sistemas"),
    ("ISP", "9623", 2023, False, "Casado"),
    ("ISP", "10314", 2023, False, "Facilitea / Wivai"),
    ("ISP", "10004", 2023, False, "ELDISSER"),
    ("HQ", "3861", 2023, False, "Medbuying"),
    ("ISP", "12178", 2024, False, "Globomatik"),
    ("ISP", "12079", 2024, False, "Globomatik"),
    ("ISP", "12715", 2024, False, "Medbuying"),
    ("ISP", "12691", 2024, False, "Medbuying"),
    ("ISP", "11068", 2024, False, "Comerciantes Cordobeses"),
    ("EP", "23099", 2024, False, "Mecanográfica Gaditana"),
    ("B2B", "143", 2024, False, "Unitecnic"),
    ("SHP", "13908", 2024, True, "Tienda"),
    ("GRNV", "86330", 2024, True, "Tienda"),
    ("MA", "40280", 2024, True, "Tienda"),
    ("AL", "99868", 2024, True, "Tienda"),
    ("SELH", "33690", 2024, True, "Tienda"),
]

N_HOY_C, N_AMP_C, N_MAX_C = len(HOY_C), len(HOY_C) + len(AMP_C), 40
N_HOY_V, N_AMP_V, N_MAX_V = len(HOY_V), len(HOY_V) + len(AMP_V), 90

# Porcentajes medidos en los dos anclajes. Clave: (año o "tot", compras/ventas).
ANCLA = {
    ("compras", "hoy"): {"2023": 0.0, "2024": 10.9, "tot": 6.5},
    ("compras", "amp"): {"2023": 8.3, "2024": 10.9, "tot": 9.8},
    ("ventas", "hoy"): {"2023": 0.0, "2024": 2.3, "tot": 1.4},
    ("ventas", "amp"): {"2023": 1.0, "2024": 2.5, "tot": 1.9},
}


def eur(n: float) -> str:
    s = f"{n:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def pct(n: float) -> str:
    return f"{n:.1f}".replace(".", ",") + " %"


def mezclar(lado: str, n: int, n_hoy: int, n_amp: int) -> tuple[dict, str]:
    """Porcentaje en la posición del mando. Devuelve cifras y el tipo de medida."""
    hoy, amp = ANCLA[(lado, "hoy")], ANCLA[(lado, "amp")]
    if n <= n_hoy:
        return dict(hoy), "medido"
    if n >= n_amp:
        return dict(amp), "medido" if n == n_amp else "sin medir"
    t = (n - n_hoy) / (n_amp - n_hoy)
    out = {k: hoy[k] + (amp[k] - hoy[k]) * t for k in hoy}
    return out, "reparto"


def pista(n: int, n_hoy: int, n_amp: int, n_max: int) -> str:
    def w(a: int) -> float:
        return 100.0 * a / n_max

    hoy_w, amp_w = w(n_hoy), w(n_amp - n_hoy)
    mas_w = 100.0 - hoy_w - amp_w
    handle = w(n)
    return f"""
    <div class="pista">
      <div class="seg hoy" style="width:{hoy_w:.2f}%">Hoy</div>
      <div class="seg amp" style="width:{amp_w:.2f}%">Ampliación</div>
      <div class="seg mas" style="width:{mas_w:.2f}%">Si pedimos más</div>
      <div class="aguja" style="left:{handle:.2f}%"></div>
    </div>
    <div class="leyenda">
      <span>Hoy · {n_hoy} facturas</span>
      <span>Ampliación · {n_amp}</span>
      <span>Tope de la prueba · {n_max}</span>
    </div>
    """


def barra_canon(valor: float, techo_lupa: float) -> str:
    lleno = max(0.0, min(100.0, valor))
    lupa = max(0.0, min(100.0, valor / techo_lupa * 100.0))
    return f"""
    <div class="canon">
      <div class="fila-bar"><span>Canon, escala 0–100 %</span><b>{pct(valor)}</b></div>
      <div class="riel"><div class="lleno" style="width:{lleno:.2f}%"></div></div>
      <div class="fila-bar lupa"><span>Lupa de los primeros {techo_lupa:.0f} puntos. Es la misma base.</span></div>
      <div class="riel lupa"><div class="lleno" style="width:{lupa:.2f}%"></div></div>
    </div>
    """


def ficha(serie: str, numero: str, extra: str, estado: str, anio: int | None = None) -> str:
    meta = extra if anio is None else f"{anio} · {extra}"
    return (
        f'<div class="ficha {estado}">'
        f'<div class="num">{serie}/{numero}</div>'
        f'<div class="meta">{meta}</div>'
        f"</div>"
    )


CSS = """
<style>
  .block-container {padding-top: 1.2rem; max-width: 1180px;}
  h1 {font-weight: 650; letter-spacing: -0.03em; font-size: 1.7rem; margin-bottom: 0.2rem;}
  .lead {color: #44403c; font-size: 1.02rem; line-height: 1.45; margin-bottom: 0.6rem;}
  .aviso {background: #fff; border: 1px solid #e7e5e4; border-radius: 12px;
          padding: 0.7rem 0.9rem; color: #44403c; font-size: 0.92rem;}
  .pista {position: relative; display: flex; height: 38px; border-radius: 10px;
          overflow: hidden; border: 1px solid #d6d3d1; margin-top: 0.4rem;}
  .seg {display: flex; align-items: center; justify-content: center;
        font-size: 0.78rem; font-weight: 650; color: #1c1917;}
  .seg.hoy {background: #1F4E79; color: white;}
  .seg.amp {background: #bfdbfe; color: #1e3a8a;}
  .seg.mas {background: #f5f5f4; color: #78716c;}
  .aguja {position: absolute; top: -4px; bottom: -4px; width: 3px; background: #b45309;
          box-shadow: 0 0 0 3px rgba(180,83,9,0.25); border-radius: 2px;}
  .leyenda {display: flex; justify-content: space-between; color: #78716c;
            font-size: 0.78rem; margin: 0.25rem 0 0.6rem;}
  .canon .fila-bar {display: flex; justify-content: space-between; font-size: 0.86rem;
                    color: #44403c; margin-top: 0.35rem;}
  .riel {height: 16px; background: #e7e5e4; border-radius: 99px; overflow: hidden; margin-top: 0.2rem;}
  .riel.lupa {position: relative; overflow: visible; background: #fde68a33; border: 1px dashed #d6d3d1;}
  .lleno {height: 100%; background: #1F4E79; border-radius: 99px;}
  .riel.lupa .lleno {background: #b45309;}
  .riel.lupa i {position: absolute; top: -3px; bottom: -3px; width: 2px; background: #1F4E79;}
  .fichas {display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.4rem;}
  .ficha {background: white; border: 1px solid #e7e5e4; border-radius: 8px; padding: 0.35rem 0.5rem; min-width: 128px;}
  .ficha.nueva {border-color: #1F4E79; box-shadow: 0 0 0 2px #bfdbfe;}
  .ficha.fuera {background: #fafaf9; color: #a8a29e; border-style: dashed;}
  .num {font-weight: 700; font-size: 0.92rem;}
  .meta {font-size: 0.75rem; color: #57534e;}
  .luz {display: inline-block; margin: 0.15rem 0.35rem 0.15rem 0; padding: 0.2rem 0.55rem;
        border-radius: 99px; font-size: 0.8rem; border: 1px solid #e7e5e4; background: #f5f5f4; color: #78716c;}
  .luz.on {background: #dcfce7; color: #166534; border-color: #86efac;}
  .estado {font-size: 0.95rem; font-weight: 650; margin: 0.2rem 0;}
  .nota {font-size: 0.84rem; color: #57534e; line-height: 1.4;}
  header[data-testid="stHeader"], .stAppHeader {display: none;}
  footer {visibility: hidden;}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)
st.markdown("# Rossellimac · hasta dónde llega la muestra")
st.markdown(
    '<p class="lead">El recálculo ya cubre el 100 % de las líneas. '
    "Estas barras son solo la factura vista en PDF. "
    "Hoy y Ampliación no se mueven: el asa dice qué pasa si pedimos más, o si recortamos la ampliación.</p>",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)
c1.metric("Hoy, en PDF", "43 facturas", "todas de 2024")
c2.metric("Ampliación cerrada", "72 facturas", "+29, con 2023 y tiendas")
c3.metric("Apple, aparte", "16 facturas", "no entra en las barras")

st.markdown(
    '<div class="aviso">Apple se queda en 16. Grapheno, Zoe Trade y Bios no salen: '
    "en 2023 y 2024 no hay factura de equipo que pedir. "
    "El porcentaje de ventas es el canon de todas las ventas, unas 126.000 facturas. "
    "No es el 12 % de la serie ISP.</div>",
    unsafe_allow_html=True,
)

b1, b2, _ = st.columns([1, 1, 3])
if b1.button("Ver la ampliación", use_container_width=True):
    st.session_state.nc = N_AMP_C
    st.session_state.nv = N_AMP_V
if b2.button("Ver solo lo de hoy", use_container_width=True):
    st.session_state.nc = N_HOY_C
    st.session_state.nv = N_HOY_V

col_c, col_v = st.columns(2, gap="large")


def columna_compras():
    st.subheader("Compras a Esprinet y TD Synnex")
    n = st.slider(
        "Facturas de compra en la muestra",
        N_HOY_C,
        N_MAX_C,
        N_AMP_C,
        key="nc",
        help="Por debajo de 18 se sale alguna de la ampliación. Por encima, aún no hay factura elegida.",
    )
    cifras, clase = mezclar("compras", n, N_HOY_C, N_AMP_C)
    dentro_amp = AMP_C[: max(0, min(n, N_AMP_C) - N_HOY_C)]
    de_mas = max(0, n - N_AMP_C)
    if n == N_HOY_C:
        rotulo = "Estás en Hoy. Ninguna factura de 2023."
    elif n == N_AMP_C:
        rotulo = "Estás en la ampliación. Estas 8 son las que ya irían en el correo."
    elif n < N_AMP_C:
        rotulo = f"Te has dejado {N_AMP_C - n} compras de la ampliación."
    else:
        rotulo = f"{de_mas} compras por encima de la ampliación. Esas aún no están elegidas."
    st.markdown(f'<div class="estado">{rotulo}</div>', unsafe_allow_html=True)
    st.markdown(pista(n, N_HOY_C, N_AMP_C, N_MAX_C), unsafe_allow_html=True)
    st.markdown(barra_canon(cifras["tot"], 15), unsafe_allow_html=True)
    cols = st.columns(3)
    cols[0].caption("2023")
    cols[0].markdown(f"**{pct(cifras['2023'])}**")
    cols[1].caption("2024")
    cols[1].markdown(f"**{pct(cifras['2024'])}**")
    cols[2].caption("2023-2024")
    cols[2].markdown(f"**{pct(cifras['tot'])}**")
    nota = {
        "medido": "Porcentaje medido.",
        "reparto": "Reparto uniforme entre las 8 facturas de la ampliación. El canon de cada una no está en esta prueba.",
        "sin medir": "A partir de la ampliación el porcentaje no está medido, así que se queda en el 9,8 %.",
    }[clase]
    st.markdown(f'<p class="nota">{nota} Canon de hoy en estas 10 facturas: {eur(sum(x[3] for x in HOY_C))}.</p>', unsafe_allow_html=True)
    luz = "on" if dentro_amp else ""
    st.markdown(
        f'<span class="luz {luz}">2023 · {len(dentro_amp)} de {len(AMP_C)}</span>',
        unsafe_allow_html=True,
    )
    html = ['<div class="fichas">']
    for i, (quien, doc, anio, _tienda) in enumerate(dentro_amp):
        estado = "nueva" if i == len(dentro_amp) - 1 else ""
        html.append(ficha(quien, doc, "compra de 2023", estado, anio))
    if de_mas:
        html.append(ficha("—", f"+{de_mas}", "sin número, no elegidas", "fuera"))
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)
    with st.expander(f"Las {N_HOY_C} de hoy, ya cotejadas"):
        for quien, doc, anio, importe in HOY_C:
            st.write(f"{quien} {doc} · {anio} · {eur(importe)}")


def columna_ventas():
    st.subheader("Ventas a empresas y tiendas")
    n = st.slider(
        "Facturas de venta en la muestra",
        N_HOY_V,
        N_MAX_V,
        N_AMP_V,
        key="nv",
        help="38 es la ampliación. Hacia la derecha el porcentaje casi no se mueve.",
    )
    cifras, clase = mezclar("ventas", n, N_HOY_V, N_AMP_V)
    extra = max(0, min(n, N_AMP_V) - N_HOY_V)
    dentro = AMP_V[:extra]
    de_mas = max(0, n - N_AMP_V)
    n_2023 = sum(1 for x in dentro if x[2] == 2023)
    n_tienda = sum(1 for x in dentro if x[3])
    if n == N_HOY_V:
        rotulo = "Estás en Hoy. Solo ventas ISP de 2024, sin tiendas y sin 2023."
    elif n == N_AMP_V:
        rotulo = "Estás en la ampliación. 1,9 % del canon de todas las ventas."
    elif n < N_AMP_V:
        rotulo = f"Te faltan {N_AMP_V - n} ventas de la ampliación."
    else:
        rotulo = f"{de_mas} ventas por encima de la ampliación. El porcentaje sigue en el 1,9 %."
    st.markdown(f'<div class="estado">{rotulo}</div>', unsafe_allow_html=True)
    st.markdown(pista(n, N_HOY_V, N_AMP_V, N_MAX_V), unsafe_allow_html=True)
    st.markdown(barra_canon(cifras["tot"], 5), unsafe_allow_html=True)
    cols = st.columns(3)
    cols[0].caption("2023")
    cols[0].markdown(f"**{pct(cifras['2023'])}**")
    cols[1].caption("2024")
    cols[1].markdown(f"**{pct(cifras['2024'])}**")
    cols[2].caption("2023-2024")
    cols[2].markdown(f"**{pct(cifras['tot'])}**")
    nota = {
        "medido": "Porcentaje medido sobre el canon de todas las ventas.",
        "reparto": "Reparto uniforme entre las 21 facturas de la ampliación. El canon de cada una no está en esta prueba.",
        "sin medir": "Aunque subas a 90, aquí el porcentaje no se recalcula. Con 100 facturas de venta seguiría alrededor del 2–3 %.",
    }[clase]
    st.markdown(
        f'<p class="nota">{nota} Canon de hoy en estas 17 facturas: {eur(sum(x[3] for x in HOY_V))}.</p>',
        unsafe_allow_html=True,
    )
    def luz(ok: bool, texto: str) -> str:
        return f'<span class="luz {"on" if ok else ""}">{texto}</span>'

    st.markdown(
        luz(n_2023 == 9, f"2023 · {n_2023} de 9")
        + luz(n_tienda == 5, f"Tiendas · {n_tienda} de 5")
        + luz(extra == len(AMP_V), f"Lista de Isabel · {extra} de {len(AMP_V)}"),
        unsafe_allow_html=True,
    )
    html = ['<div class="fichas">']
    for i, (serie, num, anio, tienda, quien) in enumerate(dentro):
        estado = "nueva" if i == len(dentro) - 1 else ""
        html.append(ficha(serie, num, quien, estado, anio))
    if de_mas:
        html.append(ficha("—", f"+{de_mas}", "sin número, no elegidas", "fuera"))
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)
    with st.expander(f"Las {N_HOY_V} de hoy, ya cotejadas"):
        for serie, num, anio, importe in HOY_V:
            st.write(f"{serie}/{num} · {anio} · {eur(importe)}")


with col_c:
    columna_compras()
with col_v:
    columna_ventas()

st.divider()
st.markdown(
    '<p class="nota">Población de canon usada en los anclajes: compras 2023 '
    f'{eur(POB["compras"]["2023"])} y 2024 {eur(POB["compras"]["2024"])}; '
    f'ventas 2023 {eur(POB["ventas"]["2023"])} y 2024 {eur(POB["ventas"]["2024"])}. '
    "Si esta página está publicada en Streamlit, cualquiera con el enlace ve estos datos. "
    "Bórrala al terminar la conversación.</p>",
    unsafe_allow_html=True,
)
