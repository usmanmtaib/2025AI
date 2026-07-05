import streamlit as st


st.set_page_config(
    page_title="Launcher Dashboard Sungai",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .hero {
            padding: 2rem;
            border-radius: 20px;
            background: linear-gradient(135deg, #0f4c81 0%, #1a8bb8 100%);
            color: white;
            box-shadow: 0 12px 30px rgba(15, 76, 129, 0.20);
        }
        .hero h1 {
            margin: 0;
            font-size: 2.2rem;
        }
        .hero p {
            margin-top: 0.5rem;
            margin-bottom: 0;
            opacity: 0.95;
        }
        .card {
            background: #ffffff;
            border: 1px solid #dbeafe;
            border-radius: 16px;
            padding: 1rem 1.1rem;
            box-shadow: 0 8px 24px rgba(15, 76, 129, 0.08);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.sidebar.title("Menu Utama")
menu = st.sidebar.radio(
    "Pilih dashboard",
    ["Dashboard Sungai", "Dashboard Arus", "Monitoring Air"],
)
st.sidebar.markdown("---")
st.sidebar.page_link(
    "dashboard_sungai.py", label="Buka Dashboard Sungai", icon="🌊"
)
st.sidebar.page_link("dashboard_arus.py", label="Buka Dashboard Arus", icon="💧")
st.sidebar.page_link("monitoring_air.py", label="Buka Monitoring Air", icon="⚙️")

st.markdown(
    """
    <div class="hero">
        <h1>Launcher Dashboard Sungai</h1>
        <p>Pilih halaman yang paling sesuai untuk kebutuhan monitoring dan perhitungan arus.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="card">
            <h3>Dashboard Sungai</h3>
            <p>Menampilkan potensi energi, kualitas air, dan grafik lengkap.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Buka Dashboard Sungai", use_container_width=True):
        st.switch_page("dashboard_sungai.py")

with col2:
    st.markdown(
        """
        <div class="card">
            <h3>Dashboard Arus</h3>
            <p>Fokus khusus pada perhitungan arus, debit, dan klasifikasi.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Buka Dashboard Arus", use_container_width=True):
        st.switch_page("dashboard_arus.py")

with col3:
    st.markdown(
        """
        <div class="card">
            <h3>Monitoring Air</h3>
            <p>Versi Streamlit sederhana untuk input cepat dan ringkasan.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Buka Monitoring Air", use_container_width=True):
        st.switch_page("monitoring_air.py")

st.markdown("---")
if menu == "Dashboard Sungai":
    st.info("Dashboard Sungai cocok untuk tampilan lengkap monitoring.")
elif menu == "Dashboard Arus":
    st.info("Dashboard Arus cocok untuk fokus hitung arus dan debit.")
else:
    st.info("Monitoring Air cocok untuk input cepat dan ringkasan sederhana.")

