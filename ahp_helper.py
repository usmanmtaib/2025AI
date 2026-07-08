import numpy as np

# Random Index (RI) values based on Saaty (1980)
RANDOM_INDEX = {
    1: 0.00,
    2: 0.00,
    3: 0.58,
    4: 0.90,
    5: 1.12,
    6: 1.24,
    7: 1.32,
    8: 1.41,
    9: 1.45,
    10: 1.49
}

def calculate_weights(matrix):
    """
    Menghitung bobot prioritas (eigenvector) dari matriks perbandingan berpasangan.
    Menggunakan metode rata-rata baris setelah normalisasi kolom.
    """
    matrix = np.array(matrix, dtype=float)
    
    # 1. Jumlahkan nilai setiap kolom
    col_sums = np.sum(matrix, axis=0)
    
    # 2. Normalisasikan matriks dengan membagi setiap elemen dengan jumlah kolomnya
    normalized_matrix = matrix / col_sums
    
    # 3. Hitung rata-rata baris untuk mendapatkan bobot (prioritas)
    weights = np.mean(normalized_matrix, axis=1)
    
    return weights

def calculate_consistency(matrix, weights):
    """
    Menghitung Consistency Index (CI) dan Consistency Ratio (CR).
    """
    matrix = np.array(matrix, dtype=float)
    n = matrix.shape[0]
    
    if n <= 2:
        return 0.0, 0.0, True  # Matriks berukuran 1 atau 2 selalu konsisten
    
    weighted_sum = np.dot(matrix, weights)
    consistency_vector = weighted_sum / weights
    lambda_max = np.mean(consistency_vector)
    ci = (lambda_max - n) / (n - 1)
    ri = RANDOM_INDEX.get(n, 1.49)
    cr = ci / ri if ri != 0 else 0.0
    is_consistent = cr < 0.1
    
    return lambda_max, cr, is_consistent