import numpy as np

def hitung_bobot_dan_cr(matrix, judul_tahap, nama_elemen):
    """
    Fungsi ini menggantikan ahp_helper.py
    Dibuat transparan agar step-by-step perhitungannya terlihat.
    """
    print(f"\n{judul_tahap}")
    matrix = np.array(matrix, dtype=float)
    n = matrix.shape[0]
    
    # STEP 1: Jumlahkan nilai setiap kolom
    col_sums = np.sum(matrix, axis=0)
    
    # STEP 2: Normalisasi Matriks (Bagi setiap nilai dengan total kolomnya)
    norm_matrix = matrix / col_sums
    
    # STEP 3: Hitung Bobot (Rata-rata dari setiap baris pada matriks normalisasi)
    weights = np.mean(norm_matrix, axis=1)
    
    # STEP 4: Hitung Rasio Konsistensi (CR)
    weighted_sum = np.dot(matrix, weights)
    consistency_vector = weighted_sum / weights
    lambda_max = np.mean(consistency_vector)
    
    ci = (lambda_max - n) / (n - 1)
    ri = 0.58 # Mengingat matriks kita ukurannya selalu 3x3, RI = 0.58
    cr = ci / ri
    
    print("Matriks Normalisasi:")
    print(np.round(norm_matrix, 3))
    print("\nHasil Bobot:")
    for i, nama in enumerate(nama_elemen):
        print(f" - {nama:<18}: {weights[i]:.4f}")
    print(f"CR = {cr:.4f} ({'Konsisten' if cr < 0.1 else 'TIDAK Konsisten'})")
    print("-" * 50)
    
    return weights

def solve_spk_pemasok():
    criteria = ["Kualitas Barang", "Harga Barang", "Waktu Pengiriman"]
    alternatives = ["UD. Maju Jaya", "UD. Sejahtera", "UD. Mandiri Bersama"]
    
    print("="*60)
    print(" PENYELESAIAN AHP STEP-BY-STEP (TANPA HELPER)")
    print("="*60)
    
    # 1. Matriks Kriteria
    criteria_matrix = np.array([
        [1,   5,   7],
        [1/5, 1,   5],
        [1/7, 1/5, 1]
    ])
    w_criteria = hitung_bobot_dan_cr(criteria_matrix, "=== TAHAP 1: BOBOT KRITERIA ===", criteria)
    
    # 2. Matriks Alternatif thd Kualitas
    quality_matrix = np.array([
        [1,   3,   5],
        [1/3, 1,   3],
        [1/5, 1/3, 1]
    ])
    w_quality = hitung_bobot_dan_cr(quality_matrix, "=== TAHAP 2: ALTERNATIF THD KUALITAS ===", alternatives)
    
    # 3. Matriks Alternatif thd Harga
    price_matrix = np.array([
        [1,   1/5, 1/3],
        [5,   1,   3],
        [3,   1/3, 1]
    ])
    w_price = hitung_bobot_dan_cr(price_matrix, "=== TAHAP 3: ALTERNATIF THD HARGA ===", alternatives)
    
    # 4. Matriks Alternatif thd Waktu
    time_matrix = np.array([
        [1,   5,   1/5],
        [1/5, 1,   1/7],
        [5,   7,   1]
    ])
    w_time = hitung_bobot_dan_cr(time_matrix, "=== TAHAP 4: ALTERNATIF THD WAKTU ===", alternatives)
    
    # 5. Sintesis: Menghitung Skor Akhir
    print("\n=== TAHAP 5: SINTESIS (SKOR AKHIR) ===")
    print("Mengalikan bobot setiap alternatif dengan bobot kriteria.")
    all_w_alternatives = np.array([w_quality, w_price, w_time]).T
    final_scores = np.dot(all_w_alternatives, w_criteria)
    
    print("\nTabel Penggabungan Bobot:")
    print(f"{'Alternatif':<20} | {'Kualitas':<10} | {'Harga':<10} | {'Waktu':<10} || {'SKOR AKHIR'}")
    print("-" * 75)
    for i, alt in enumerate(alternatives):
        print(f"{alt:<20} | {w_quality[i]:.4f}     | {w_price[i]:.4f}     | {w_time[i]:.4f}     || {final_scores[i]:.4f}")
    
    print("\n=== KESIMPULAN PERINGKAT ===")
    results = sorted(zip(alternatives, final_scores), key=lambda x: x[1], reverse=True)
    for rank, (alt, score) in enumerate(results, 1):
        print(f"   Peringkat {rank}: {alt} (Skor: {score:.4f})")

if __name__ == "__main__":
    np.set_printoptions(suppress=True)
    solve_spk_pemasok()