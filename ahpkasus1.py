import numpy as np
from ahp_helper import calculate_weights, calculate_consistency

def solve_spk_pemasok():
    # 1. Definisi Kriteria dan Alternatif
    criteria = ["Kualitas Barang", "Harga Barang", "Waktu Pengiriman"]
    alternatives = ["UD. Maju Jaya", "UD. Sejahtera", "UD. Mandiri Bersama"]
    
    # 2. Matriks Perbandingan Berpasangan untuk Kriteria
    # Kualitas vs Harga: 5
    # Kualitas vs Waktu: 7
    # Harga vs Waktu: 5
    criteria_matrix = np.array([
        [1,   5,   7],   # Kualitas
        [1/5, 1,   5],   # Harga
        [1/7, 1/5, 1]    # Waktu
    ])
    
    # 3. Matriks Perbandingan Berpasangan untuk Alternatif di setiap Kriteria
    
    # ALTERNATIF > KRITERIA KUALITAS
    # 1. MJ vs S: 3 (Sedikit Lebih Bagus)
    # 2. MJ vs MB: 5 (Lebih Bagus)
    # 3. S vs MB: 3 (Sedikit Lebih Bagus)
    quality_matrix = np.array([
        [1,   3,   5],   # MJ
        [1/3, 1,   3],   # S
        [1/5, 1/3, 1]    # MB
    ])
    
    # ALTERNATIF > KRITERIA HARGA
    # 1. S vs MB: 3
    # 2. S vs MJ: 5
    # 3. MB vs MJ: 3
    price_matrix = np.array([
        [1,   1/5, 1/3], # MJ (MJ vs S=1/5, MJ vs MB=1/3)
        [5,   1,   3],   # S (S vs MJ=5, S vs MB=3)
        [3,   1/3, 1]    # MB (MB vs MJ=3, MB vs S=1/3)
    ])
    
    # ALTERNATIF > KRITERIA WAKTU PENGIRIMAN
    # 1. MB vs MJ: 5
    # 2. MB vs S: 7
    # 3. MJ vs S: 5
    time_matrix = np.array([
        [1,   5,   1/5], # MJ (MJ vs S=5, MJ vs MB=1/5)
        [1/5, 1,   1/7], # S (S vs MJ=1/5, S vs MB=1/7)
        [5,   7,   1]    # MB (MB vs MJ=5, MB vs S=7)
    ])
    
    # 4. Hitung Bobot dan Konsistensi
    
    # Bobot Kriteria
    w_criteria = calculate_weights(criteria_matrix)
    lm_c, cr_c, cons_c = calculate_consistency(criteria_matrix, w_criteria)
    
    # Bobot Alternatif per Kriteria
    w_quality = calculate_weights(quality_matrix)
    w_price = calculate_weights(price_matrix)
    w_time = calculate_weights(time_matrix)
    
    # 5. Sintesis (Menghitung Skor Akhir)
    all_w_alternatives = np.array([w_quality, w_price, w_time]).T
    final_scores = np.dot(all_w_alternatives, w_criteria)
    
    # 6. Menampilkan Hasil
    print("=== HASIL ANALISIS AHP: PEMILIHAN PEMASOK PT. SPK ===\n")
    
    print("1. Bobot Kriteria:")
    for i, c in enumerate(criteria):
        print(f"   - {c}: {w_criteria[i]:.4f}")
    print(f"   Consistency Ratio (CR): {cr_c:.4f} ({'Konsisten' if cons_c else 'TIDAK Konsisten'})\n")
    
    print("2. Bobot Alternatif per Kriteria:")
    print(f"{'Alternatif':<20} | {'Kualitas':<10} | {'Harga':<10} | {'Waktu':<10}")
    print("-" * 60)
    for i, alt in enumerate(alternatives):
        print(f"{alt:<20} | {w_quality[i]:.4f}     | {w_price[i]:.4f}     | {w_time[i]:.4f}")
    print()
    
    print("3. Skor Akhir dan Ranking:")
    results = []
    for i, alt in enumerate(alternatives):
        results.append((alt, final_scores[i]))
    
    # Urutkan berdasarkan skor tertinggi
    results.sort(key=lambda x: x[1], reverse=True)
    
    for rank, (alt, score) in enumerate(results, 1):
        print(f"   Rank {rank}: {alt} dengan skor {score:.4f}")
        
    print(f"\nKesimpulan: Pemasok terbaik yang disarankan adalah {results[rank-rank][0]}.")

if __name__ == "__main__":
    solve_spk_pemasok()
