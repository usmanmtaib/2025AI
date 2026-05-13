def hitung_luas_penampang(lebar, dalam):
    return lebar * dalam


def hitung_daya(luas, arus, debit):
    # Rumus berdasarkan permintaan: Daya = Luas * Arus * Debit
    return luas * arus * debit


def kategori_arus(arus):
    if arus < 0.5:
        return "RENDAH"
    else:
        return "TINGGI"


def cek_kualitas_air(suhu, tds):
    # Standar sederhana: Suhu normal 25-30, TDS baik < 500
    status_suhu = "Normal" if 25 <= suhu <= 30 else "Perlu Perhatian"
    status_tds = "Baik" if tds < 500 else "Buruk"
    return status_suhu, status_tds


def tampilkan_dashboard():
    print("=" * 40)
    print("   DASHBOARD MONITORING AIR & DAYA")
    print("=" * 40)

    # --- INPUT DATA (Simulasi Dashboard) ---
    try:
        lebar = float(input("Masukkan Lebar Penampang (m): "))
        dalam = float(input("Masukkan Kedalaman Air (m): "))
        arus = float(input("Masukkan Kecepatan Arus (m/s): "))
        debit = float(input("Masukkan Debit Air (m3/s): "))
        suhu = float(input("Masukkan Suhu Air (°C): "))
        tds = float(input("Masukkan Nilai TDS (ppm): "))

        # --- PROSES PERHITUNGAN ---
        luas = hitung_luas_penampang(lebar, dalam)
        daya = hitung_daya(luas, arus, debit)
        kat_arus = kategori_arus(arus)
        status_suhu, status_tds = cek_kualitas_air(suhu, tds)

        # --- OUTPUT DASHBOARD ---
        print("\n" + "-" * 40)
        print(f"{'PARAMETER':<20} | {'HASIL':<15}")
        print("-" * 40)
        print(f"{'Luas Penampang':<20} | {luas:>10.2f} m2")
        print(f"{'Kecepatan Arus':<20} | {arus:>10.2f} m/s")
        print(f"{'Kategori Arus':<20} | {kat_arus:>10}")
        print(f"{'Debit Air':<20} | {debit:>10.2f} m3/s")
        print("-" * 40)
        print(f"{'TOTAL DAYA':<20} | {daya:>10.2f} Watt")
        print("-" * 40)
        print(f"{'KUALITAS AIR':<20}")
        print(f"- Suhu: {suhu}°C ({status_suhu})")
        print(f"- TDS: {tds} ppm ({status_tds})")
        print("-" * 40)

    except ValueError:
        print("Kesalahan: Harap masukkan angka saja!")


if __name__ == "__main__":
    tampilkan_dashboard()
