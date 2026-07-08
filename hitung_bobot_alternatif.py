import numpy as np

def hitung_ahp_step_by_step(matrix, nama_kriteria, nama_alternatif):
    print(f"\n{'='*60}")
    print(f" ANALISIS ALTERNATIF TERHADAP KRITERIA: {nama_kriteria.upper()}")
    print(f"{'='*60}")
    
    # Step 1: Matriks Perbandingan Berpasangan Awal
    print("=== STEP 1: Matriks Perbandingan Berpasangan ===")
    print(np.round(matrix, 3))
    print("\n")
    
    # Step 2: Jumlahkan nilai di setiap kolom
    col_sums = np.sum(matrix, axis=0)
    print("=== STEP 2: Jumlah Masing-masing Kolom ===")
    print(np.round(col_sums, 3))
    print("\n")
    
    # Step 3: Normalisasi Matriks (Nilai tiap sel dibagi dengan total kolomnya)
    normalized_matrix = matrix / col_sums
    print("=== STEP 3: Matriks Normalisasi ===")
    print(np.round(normalized_matrix, 3))
    print("\n")
    
    # Step 4: Hitung Vektor Eigen (Rata-rata dari tiap baris matriks normalisasi)
    eigen_vector = np.mean(normalized_matrix, axis=1)
    print("=== STEP 4: Bobot Prioritas Alternatif ===")
    for i, alt in enumerate(nama_alternatif):
        print(f"- {alt:<20}: {eigen_vector[i]:.4f}")
    print("\n")
    
    # Step 5: Menghitung Rasio Konsistensi (CR)
    print("=== STEP 5: Pengecekan Konsistensi (CR) ===")
    weighted_sum = np.dot(matrix, eigen_vector)
    consistency_vector = weighted_sum / eigen_vector
    
    n = matrix.shape[0]                  # Ukuran matriks (3x3, maka n=3)
    lambda_max = np.mean(consistency_vector) # Nilai Eigen Maksimum
    ci = (lambda_max - n) / (n - 1)      # Consistency Index
    ri = 0.58                            # Random Index untuk n=3 berdasarkan tabel Saaty
    cr = ci / ri                         # Consistency Ratio
    
    print(f"- Lambda Max : {lambda_max:.4f}")
    print(f"- CI         : {ci:.4f}")
    print(f"- CR         : {cr:.4f}")
    
    if cr < 0.1:
        print("=> KESIMPULAN: Penilaian KONSISTEN (CR < 0.1)")
    else:
        print("=> KESIMPULAN: Penilaian TIDAK KONSISTEN (CR >= 0.1). Perlu revisi matriks!")
        
    return eigen_vector

def main():
    alternatives = ["UD. Maju Jaya", "UD. Sejahtera", "UD. Mandiri Bersama"]
    
    # 1. Matriks Kriteria Kualitas
    # - Maju Jaya vs Sejahtera = 3
    # - Maju Jaya vs Mandiri Bersama = 5
    # - Sejahtera vs Mandiri Bersama = 3
    matriks_kualitas = np.array([
        [1,   3,   5],
        [1/3, 1,   3],
        [1/5, 1/3, 1]
    ])
    
    # 2. Matriks Kriteria Harga
    # - Sejahtera vs Mandiri Bersama = 3
    # - Sejahtera vs Maju Jaya = 5
    # - Mandiri Bersama vs Maju Jaya = 3
    matriks_harga = np.array([
        [1,   1/5, 1/3], # MJ vs S = 1/5, MJ vs MB = 1/3
        [5,   1,   3],   # S vs MJ = 5, S vs MB = 3
        [3,   1/3, 1]    # MB vs MJ = 3, MB vs S = 1/3
    ])
    
    # 3. Matriks Kriteria Waktu Pengiriman
    # - Mandiri Bersama vs Maju Jaya = 5
    # - Mandiri Bersama vs Sejahtera = 7 (Mutlak)
    # - Maju Jaya vs Sejahtera = 5
    matriks_waktu = np.array([
        [1,   5,   1/5], # MJ vs S = 5, MJ vs MB = 1/5
        [1/5, 1,   1/7], # S vs MJ = 1/5, S vs MB = 1/7
        [5,   7,   1]    # MB vs MJ = 5, MB vs S = 7
    ])
    
    # Menjalankan perhitungan untuk masing-masing kriteria
    w_kualitas = hitung_ahp_step_by_step(matriks_kualitas, "Kualitas Barang", alternatives)
    w_harga    = hitung_ahp_step_by_step(matriks_harga, "Harga Barang", alternatives)
    w_waktu    = hitung_ahp_step_by_step(matriks_waktu, "Waktu Pengiriman", alternatives)

if __name__ == "__main__":
    np.set_printoptions(suppress=True)
    main()