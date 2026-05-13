from datetime import datetime

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ============================================================
# KONFIGURASI HALAMAN
# ============================================================
st.set_page_config(
    page_title="Dashboard Monitoring Sungai IoT",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# CSS KUSTOM
# ============================================================
st.markdown(
    """
    <style>
        .main-title {
            font-size: 2rem;
            font-weight: bold;
            color: #1a6fa8;
            text-align: center;
        }
        .sub-title {
            font-size: 1rem;
            color: #888;
            text-align: center;
            margin-bottom: 20px;
        }
        .status-box {
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            font-size: 1.1rem;
            font-weight: bold;
        }
        .status-rendah  { background-color: #fde8e8; color: #c0392b; }
        .status-sedang  { background-color: #fef9e7; color: #d4ac0d; }
        .status-tinggi  { background-color: #e8f8f5; color: #1e8449; }
        .kualitas-baik  { background-color: #e8f8f5; color: #1e8449; border-radius:8px; padding:10px; }
        .kualitas-sedang{ background-color: #fef9e7; color: #d4ac0d; border-radius:8px; padding:10px; }
        .kualitas-buruk { background-color: #fde8e8; color: #c0392b; border-radius:8px; padding:10px; }
    </style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# FUNGSI - LOGIKA PERHITUNGAN
# ============================================================
def hitung_luas_penampang(lebar, kedalaman):
    """Luas penampang sungai (persegi): A = lebar x kedalaman"""
    return lebar * kedalaman


def hitung_debit(A, v):
    """Debit Air: Q = A x v"""
    return A * v


def hitung_daya(A, v):
    """
    Daya Kinetik Air:
    P = 0.5 x rho x A x v^3 x efisiensi
    """
    rho = 1000  # kg/m3 (massa jenis air)
    efisiensi = 0.35  # 35% efisiensi turbin standar
    return 0.5 * rho * A * (v**3) * efisiensi


def klasifikasi_arus(v):
    """
    Standar klasifikasi kecepatan arus sungai:
    - Rendah  : < 0.5 m/s
    - Sedang  : 0.5 - 1.5 m/s
    - Tinggi  : > 1.5 m/s
    """
    if v < 0.5:
        return (
            "RENDAH",
            "🔴",
            "status-rendah",
            "Tidak potensial untuk pembangkit listrik",
        )
    elif v <= 1.5:
        return "SEDANG", "🟡", "status-sedang", "Cukup potensial (Pico-Hydro)"
    else:
        return "TINGGI", "🟢", "status-tinggi", "Sangat potensial (Micro-Hydro)"


def klasifikasi_suhu(suhu):
    """
    Standar suhu air sungai:
    - Normal     : 20 - 30 °C
    - Abnormal   : di luar rentang tersebut
    """
    if 20 <= suhu <= 30:
        return "Normal ✅", "kualitas-baik"
    elif suhu < 20:
        return "Terlalu Dingin ❄️", "kualitas-sedang"
    else:
        return "Terlalu Panas 🔥", "kualitas-buruk"


def klasifikasi_tds(tds):
    """
    Standar TDS (Total Dissolved Solids):
    - Bagus   : < 500 ppm
    - Sedang  : 500 - 1000 ppm
    - Buruk   : > 1000 ppm
    """
    if tds < 500:
        return "Bersih ✅", "kualitas-baik"
    elif tds <= 1000:
        return "Perlu Filter ⚠️", "kualitas-sedang"
    else:
        return "Tercemar ❌", "kualitas-buruk"


def buat_grafik_daya(v_saat_ini):
    """Grafik potensi daya vs kecepatan arus (0 - 3 m/s)"""
    v_range = np.linspace(0, 3, 100)
    A_tetap = 1.0  # luas referensi
    daya_range = [hitung_daya(A_tetap, v) for v in v_range]

    fig = go.Figure()

    # Area zona
    fig.add_vrect(
        x0=0,
        x1=0.5,
        fillcolor="#fde8e8",
        opacity=0.3,
        line_width=0,
        annotation_text="Rendah",
        annotation_position="top left",
    )
    fig.add_vrect(
        x0=0.5,
        x1=1.5,
        fillcolor="#fef9e7",
        opacity=0.3,
        line_width=0,
        annotation_text="Sedang",
        annotation_position="top left",
    )
    fig.add_vrect(
        x0=1.5,
        x1=3.0,
        fillcolor="#e8f8f5",
        opacity=0.3,
        line_width=0,
        annotation_text="Tinggi",
        annotation_position="top left",
    )

    # Garis kurva daya
    fig.add_trace(
        go.Scatter(
            x=v_range,
            y=daya_range,
            mode="lines",
            line=dict(color="#1a6fa8", width=3),
            name="Potensi Daya (W)",
        )
    )

    # Titik posisi sensor saat ini
    daya_saat_ini = hitung_daya(A_tetap, v_saat_ini)
    fig.add_trace(
        go.Scatter(
            x=[v_saat_ini],
            y=[daya_saat_ini],
            mode="markers",
            marker=dict(size=14, color="red", symbol="circle"),
            name=f"Sensor: {v_saat_ini} m/s",
        )
    )

    fig.update_layout(
        title="Grafik Potensi Daya vs Kecepatan Arus",
        xaxis_title="Kecepatan Arus v (m/s)",
        yaxis_title="Potensi Daya P (Watt)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=380,
    )
    fig.update_xaxes(showgrid=True, gridcolor="#ececec")
    fig.update_yaxes(showgrid=True, gridcolor="#ececec")
    return fig


def buat_grafik_simulasi(n=30):
    """Grafik simulasi data historis sensor (Arus, Suhu, TDS)"""
    waktu = pd.date_range(end=datetime.now(), periods=n, freq="1min")
    df = pd.DataFrame(
        {
            "Waktu": waktu,
            "Arus": np.random.uniform(0.3, 2.5, n).round(2),
            "Suhu": np.random.uniform(22, 32, n).round(1),
            "TDS": np.random.randint(100, 900, n).astype(float),
        }
    )
    return df


def buat_gauge(nilai, judul, satuan, min_val, max_val, batas_rendah, batas_tinggi):
    """Membuat gauge chart (speedometer)"""
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number+delta",
            value=nilai,
            title={"text": f"{judul} ({satuan})", "font": {"size": 14}},
            gauge={
                "axis": {"range": [min_val, max_val]},
                "bar": {"color": "#1a6fa8"},
                "steps": [
                    {"range": [min_val, batas_rendah], "color": "#fde8e8"},
                    {"range": [batas_rendah, batas_tinggi], "color": "#fef9e7"},
                    {"range": [batas_tinggi, max_val], "color": "#e8f8f5"},
                ],
                "threshold": {
                    "line": {"color": "red", "width": 4},
                    "thickness": 0.75,
                    "value": nilai,
                },
            },
        )
    )
    fig.update_layout(height=250, margin=dict(l=20, r=20, t=40, b=20))
    return fig


# ============================================================
# SIDEBAR - INPUT SENSOR IOT
# ============================================================
with st.sidebar:
    st.image("https://img.icons8.com/color/96/river.png", width=80)
    st.markdown("## ⚙️ Input Sensor IoT")
    st.markdown("---")

    st.markdown("### 📐 Dimensi Sungai")
    lebar = st.number_input(
        "Lebar Sungai (m)", min_value=0.1, max_value=100.0, value=2.0, step=0.1
    )
    kedalaman = st.number_input(
        "Kedalaman Air (m)", min_value=0.1, max_value=50.0, value=1.0, step=0.1
    )

    st.markdown("### 💧 Data Sensor Aliran")
    v_sensor = st.slider(
        "Kecepatan Arus (m/s)", min_value=0.0, max_value=3.0, value=1.2, step=0.01
    )

    st.markdown("### 🌡️ Kualitas Air")
    suhu_sensor = st.slider(
        "Suhu Air (°C)", min_value=10.0, max_value=45.0, value=26.0, step=0.1
    )
    tds_sensor = st.number_input(
        "Nilai TDS (ppm)", min_value=0, max_value=5000, value=200
    )

    st.markdown("---")
    st.caption(f"🕒 Update: {datetime.now().strftime('%H:%M:%S')}")

# ============================================================
# HITUNG SEMUA NILAI
# ============================================================
luas = hitung_luas_penampang(lebar, kedalaman)
debit = hitung_debit(luas, v_sensor)
daya = hitung_daya(luas, v_sensor)
kat_arus, emoji_arus, css_arus, saran_arus = klasifikasi_arus(v_sensor)
stat_suhu, css_suhu = klasifikasi_suhu(suhu_sensor)
stat_tds, css_tds = klasifikasi_tds(tds_sensor)
lampu = int(daya / 10)

# ============================================================
# TAMPILAN UTAMA
# ============================================================
st.markdown(
    '<p class="main-title">🌊 Dashboard Monitoring Potensi Energi Sungai</p>',
    unsafe_allow_html=True,
)
st.markdown(
    '<p class="sub-title">Sistem IoT Pemantauan Kecepatan Arus, Daya Listrik & Kualitas Air</p>',
    unsafe_allow_html=True,
)

# --- ROW 1: METRIK UTAMA ---
st.markdown("### 📊 Ringkasan Data Sensor")
m1, m2, m3, m4, m5 = st.columns(5)

m1.metric("📐 Luas Penampang", f"{luas:.2f} m²", f"L:{lebar}m × D:{kedalaman}m")
m2.metric("💧 Debit Air", f"{debit:.3f} m³/s", "A × v")
m3.metric("⚡ Potensi Daya", f"{daya:.1f} W", "Efisiensi 35%")
m4.metric("🌀 Kecepatan Arus", f"{v_sensor:.2f} m/s", kat_arus)
m5.metric("💡 Est. Lampu LED", f"{lampu} buah", "@10W per lampu")

st.markdown("---")

# --- ROW 2: STATUS ARUS + GRAFIK POTENSI DAYA ---
col_kiri, col_kanan = st.columns([1, 2])

with col_kiri:
    st.markdown("### 🔍 Status Klasifikasi Arus")
    st.markdown(
        f"""
        <div class="status-box {css_arus}">
            {emoji_arus} KATEGORI ARUS: {kat_arus}<br>
            <small>{saran_arus}</small>
        </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Tabel Referensi Standar
    st.markdown("#### 📋 Tabel Standar Kecepatan")
    df_standar = pd.DataFrame(
        {
            "Kategori": ["🔴 Rendah", "🟡 Sedang", "🟢 Tinggi"],
            "Kecepatan": ["< 0.5 m/s", "0.5 - 1.5 m/s", "> 1.5 m/s"],
            "Potensi": ["Tidak Potensial", "Pico-Hydro", "Micro-Hydro"],
        }
    )
    st.dataframe(df_standar, hide_index=True, use_container_width=True)

with col_kanan:
    st.markdown("### 📈 Kurva Potensi Daya vs Kecepatan Arus")
    st.plotly_chart(buat_grafik_daya(v_sensor), use_container_width=True)

st.markdown("---")

# --- ROW 3: GAUGE CHART ---
st.markdown("### 🎯 Gauge Sensor Real-time")
g1, g2, g3 = st.columns(3)

with g1:
    st.plotly_chart(
        buat_gauge(v_sensor, "Kecepatan Arus", "m/s", 0, 3, 0.5, 1.5),
        use_container_width=True,
    )
with g2:
    st.plotly_chart(
        buat_gauge(suhu_sensor, "Suhu Air", "°C", 10, 45, 20, 30),
        use_container_width=True,
    )
with g3:
    st.plotly_chart(
        buat_gauge(tds_sensor, "TDS", "ppm", 0, 2000, 500, 1000),
        use_container_width=True,
    )

st.markdown("---")

# --- ROW 4: KUALITAS AIR ---
st.markdown("### 🧪 Status Kualitas Air")
k1, k2, k3 = st.columns(3)

with k1:
    st.markdown(
        f"""
        <div class="{css_suhu}">
            <b>🌡️ Suhu Air</b><br>
            Nilai: <b>{suhu_sensor} °C</b><br>
            Status: <b>{stat_suhu}</b><br>
            Standar: 20°C - 30°C
        </div>
    """,
        unsafe_allow_html=True,
    )

with k2:
    st.markdown(
        f"""
        <div class="{css_tds}">
            <b>🧂 TDS (Total Dissolved Solids)</b><br>
            Nilai: <b>{tds_sensor} ppm</b><br>
            Status: <b>{stat_tds}</b><br>
            Standar: &lt; 500 ppm (Air Bersih)
        </div>
    """,
        unsafe_allow_html=True,
    )

with k3:
    st.markdown(
        f"""
        <div class="kualitas-baik" style="background:#eaf3fb; color:#1a6fa8;">
            <b>⚡ Estimasi Daya Listrik</b><br>
            Total Daya: <b>{daya:.2f} W</b><br>
            Lampu LED 10W: <b>{lampu} buah</b><br>
            Debit: <b>{debit:.3f} m³/s</b>
        </div>
    """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# --- ROW 5: GRAFIK HISTORIS SIMULASI ---
st.markdown("### 📉 Grafik Historis Sensor (Simulasi 30 Menit Terakhir)")
df_hist = buat_grafik_simulasi(30)

tab1, tab2, tab3 = st.tabs(["💧 Kecepatan Arus", "🌡️ Suhu Air", "🧂 TDS"])

with tab1:
    fig_arus = px.line(
        df_hist,
        x="Waktu",
        y="Arus",
        title="Kecepatan Arus (m/s) - 30 Menit Terakhir",
        color_discrete_sequence=["#1a6fa8"],
    )
    fig_arus.add_hline(
        y=0.5,
        line_dash="dash",
        line_color="#f39c12",
        annotation_text="Batas Rendah (0.5)",
    )
    fig_arus.add_hline(
        y=1.5,
        line_dash="dash",
        line_color="#1e8449",
        annotation_text="Batas Tinggi (1.5)",
    )
    fig_arus.update_layout(plot_bgcolor="white", height=350)
    st.plotly_chart(fig_arus, use_container_width=True)

with tab2:
    fig_suhu = px.line(
        df_hist,
        x="Waktu",
        y="Suhu",
        title="Suhu Air (°C) - 30 Menit Terakhir",
        color_discrete_sequence=["#e74c3c"],
    )
    fig_suhu.add_hline(
        y=20,
        line_dash="dash",
        line_color="#f39c12",
        annotation_text="Batas Bawah (20°C)",
    )
    fig_suhu.add_hline(
        y=30,
        line_dash="dash",
        line_color="#c0392b",
        annotation_text="Batas Atas (30°C)",
    )
    fig_suhu.update_layout(plot_bgcolor="white", height=350)
    st.plotly_chart(fig_suhu, use_container_width=True)

with tab3:
    fig_tds = px.bar(
        df_hist,
        x="Waktu",
        y="TDS",
        title="Nilai TDS (ppm) - 30 Menit Terakhir",
        color_discrete_sequence=["#8e44ad"],
    )
    fig_tds.add_hline(
        y=500,
        line_dash="dash",
        line_color="#f39c12",
        annotation_text="Batas Baik (500 ppm)",
    )
    fig_tds.add_hline(
        y=1000,
        line_dash="dash",
        line_color="#c0392b",
        annotation_text="Batas Buruk (1000 ppm)",
    )
    fig_tds.update_layout(plot_bgcolor="white", height=350)
    st.plotly_chart(fig_tds, use_container_width=True)

# --- FOOTER ---
st.markdown("---")
st.caption(
    "🌊 Dashboard IoT Monitoring Sungai | Dibuat dengan Python & Streamlit | Data Sensor Real-time"
)
