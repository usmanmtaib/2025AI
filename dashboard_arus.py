from datetime import datetime

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from air_helpers import hitung_debit, hitung_luas_penampang, klasifikasi_arus

st.set_page_config(
    page_title="Dashboard Arus Sungai",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
        .title {
            font-size: 2.2rem;
            font-weight: 800;
            text-align: center;
            color: #0f4c81;
            margin-bottom: 0.25rem;
        }
        .subtitle {
            font-size: 1rem;
            text-align: center;
            color: #5f6b7a;
            margin-bottom: 1.5rem;
        }
        .card {
            background: linear-gradient(135deg, #eef7ff 0%, #ffffff 100%);
            border: 1px solid #dbeafe;
            border-radius: 16px;
            padding: 1rem 1.1rem;
            box-shadow: 0 8px 24px rgba(15, 76, 129, 0.08);
        }
        .badge {
            display: inline-block;
            padding: 0.35rem 0.7rem;
            border-radius: 999px;
            font-weight: 700;
        }
        .rendah { background: #fde8e8; color: #c0392b; }
        .sedang { background: #fef9e7; color: #b9770e; }
        .tinggi { background: #e8f8f5; color: #1e8449; }
        .info-box {
            background: #0f4c81;
            border-left: 5px solid #63b3ed;
            padding: 0.9rem 1rem;
            border-radius: 10px;
            color: #ffffff;
            line-height: 1.8;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def buat_grafik_arus(v_now):
    v_range = np.linspace(0, 3, 150)
    debit_norm = v_range * 100
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=v_range,
            y=debit_norm,
            mode="lines",
            line=dict(color="#0f4c81", width=3),
            name="Skala Arus",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[v_now],
            y=[v_now * 100],
            mode="markers",
            marker=dict(size=14, color="#ff4d4d"),
            name="Arus Saat Ini",
        )
    )
    fig.add_vrect(x0=0, x1=0.5, fillcolor="#fde8e8", opacity=0.35, line_width=0)
    fig.add_vrect(x0=0.5, x1=1.5, fillcolor="#fef9e7", opacity=0.35, line_width=0)
    fig.add_vrect(x0=1.5, x1=3.0, fillcolor="#e8f8f5", opacity=0.35, line_width=0)
    fig.update_layout(
        title="Zona Klasifikasi Arus",
        xaxis_title="Kecepatan Arus (m/s)",
        yaxis_title="Skala Visual",
        height=360,
        plot_bgcolor="white",
        paper_bgcolor="white",
        showlegend=True,
    )
    return fig


with st.sidebar:
    st.image("river_icon.svg", width=86)
    st.markdown("## Input Arus")
    st.markdown("---")
    lebar = st.number_input("Lebar Sungai (m)", min_value=0.1, value=2.0, step=0.1)
    kedalaman = st.number_input("Kedalaman Air (m)", min_value=0.1, value=1.0, step=0.1)
    kecepatan = st.slider(
        "Kecepatan Arus (m/s)", min_value=0.0, max_value=3.0, value=1.2, step=0.01
    )
    st.markdown("---")
    st.caption(f"Update: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")


luas = hitung_luas_penampang(lebar, kedalaman)
debit = hitung_debit(luas, kecepatan)
kategori, css_kategori, saran = klasifikasi_arus(kecepatan)


st.markdown(
    '<div class="title">Dashboard Klasifikasi Arus</div>', unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Pengukuran arus, luas penampang, dan debit air.</div>',
    unsafe_allow_html=True,
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Luas Penampang", f"{luas:.2f} m²")
col2.metric("Kecepatan Arus", f"{kecepatan:.2f} m/s")
col3.metric("Debit Air", f"{debit:.3f} m³/s")
col4.metric("Kategori Arus", kategori)

st.markdown("---")

left, right = st.columns([1, 2])

with left:
    st.markdown("### Ringkasan Arus")
    st.markdown(
        f"""
        <div class="card">
            <div class="badge {css_kategori}">Arus {kategori}</div>
            <p style="margin-top:0.8rem; margin-bottom:0.4rem;"><b>Lebar:</b> {lebar:.2f} m</p>
            <p style="margin-bottom:0.4rem;"><b>Kedalaman:</b> {kedalaman:.2f} m</p>
            <p style="margin-bottom:0.4rem;"><b>Luas:</b> {luas:.2f} m²</p>
            <p style="margin-bottom:0.4rem;"><b>Debit:</b> {debit:.3f} m³/s</p>
            <p style="margin-bottom:0;"><b>Rekomendasi:</b> {saran}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### Referensi Kategori")
    ref = pd.DataFrame(
        {
            "Kategori": ["Rendah", "Sedang", "Tinggi"],
            "Rentang": ["< 0.5 m/s", "0.5 - 1.5 m/s", "> 1.5 m/s"],
            "Catatan": [
                "Sulit dimanfaatkan",
                "Mulai layak dihitung",
                "Paling ideal untuk energi",
            ],
        }
    )
    st.dataframe(ref, use_container_width=True, hide_index=True)

with right:
    st.markdown("### Grafik Arus")
    st.plotly_chart(buat_grafik_arus(kecepatan), use_container_width=True)

st.markdown("---")
st.markdown("### Panduan Cepat")
st.markdown(
    """
    <div class="info-box">
        1. Isi lebar dan kedalaman sungai pada sidebar.<br>
        2. Atur kecepatan arus yang terukur dari sensor.<br>
        3. Lihat hasil luas penampang, debit, dan kategori arus secara langsung.<br>

    </div>
    """,
    unsafe_allow_html=True,
)
