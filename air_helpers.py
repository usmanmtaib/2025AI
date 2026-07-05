def hitung_luas_penampang(lebar, kedalaman):
    """Luas penampang sungai."""
    return lebar * kedalaman


def hitung_debit(luas, kecepatan):
    """Debit air sederhana."""
    return luas * kecepatan


def hitung_daya(luas, kecepatan, efisiensi=0.35, rho=1000):
    """Estimasi daya kinetik air."""
    return 0.5 * rho * luas * (kecepatan**3) * efisiensi


def klasifikasi_arus(kecepatan):
    """Klasifikasi arus untuk dashboard."""
    if kecepatan < 0.5:
        return "RENDAH", "status-rendah", "Tidak potensial untuk pembangkit listrik"
    if kecepatan <= 1.5:
        return "SEDANG", "status-sedang", "Cukup potensial (Pico-Hydro)"
    return "TINGGI", "status-tinggi", "Sangat potensial (Micro-Hydro)"


def klasifikasi_suhu(suhu):
    if 20 <= suhu <= 30:
        return "Normal ✅", "kualitas-baik"
    if suhu < 20:
        return "Terlalu Dingin ❄️", "kualitas-sedang"
    return "Terlalu Panas 🔥", "kualitas-buruk"


def klasifikasi_tds(tds):
    if tds < 500:
        return "Bersih ✅", "kualitas-baik"
    if tds <= 1000:
        return "Perlu Filter ⚠️", "kualitas-sedang"
    return "Tercemar ❌", "kualitas-buruk"

