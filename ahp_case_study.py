import numpy as np
import pandas as pd
from ahp_helper import calculate_weights, calculate_consistency

def print_section(title):
    print("\n" + "="*60)
    print(f" {title.upper()} ")
    print("="*60)

def main():
    # 1. Definisi Masalah
    criteria = ['Kualitas', 'Harga', 'Pengiriman', 'Layanan']
    alternatives = ['Supplier A', 'Supplier B', 'Supplier C']
    
    print_section("Studi Kasus AHP: Pemilihan Supplier Terbaik")
    print(f"Kriteria: {', '.join(criteria)}")
    print(f"Alternatif: {', '.join(alternatives)}")
    
    # 2. Perbandingan Berpasangan antar Kriteria
    # Susunan: [Kualitas, Harga, Pengiriman, Layanan]
    criteria_matrix = np.array([
        [1.0,  1/3,  2.0,  4.0],  # Kualitas
        [3.0,  1.0,  5.0,  6.0],  # Harga
        [1/2,  1/5,  1.0,  2.0],  # Pengiriman
        [1/4,  1/6,  1/2,  1.0]   # Layanan
    ])
    
    # Hitung bobot kriteria
    criteria_weights = calculate_weights(criteria_matrix)
    lambda_max_c, cr_c, is_consistent_c = calculate_consistency(criteria_matrix, criteria_weights)
    
    print_section("1. Analisis Kriteria")
    df_criteria_matrix = pd.DataFrame(criteria_matrix, index=criteria, columns=criteria)
    print("\nMatriks Perbandingan Berpasangan Kriteria:")
    print(df_criteria_matrix.round(3))
    
    print("\nHasil Bobot Prioritas Kriteria:")
    for crit, weight in zip(criteria, criteria_weights):
        print(f"- {crit}: {weight:.4f} ({weight*100:.2f}%)")
        
    print(f"\nEvaluasi Konsistensi Kriteria:")
    print(f"- Lambda Max : {lambda_max_c:.4f}")
    print(f"- Consistency Ratio (CR): {cr_c:.4f}")
    print(f"- Status Konsistensi    : {'KONSISTEN' if is_consistent_c else 'TIDAK KONSISTEN'}")
    
    if not is_consistent_c:
        print("PERINGATAN: Matriks kriteria tidak konsisten. Mohon tinjau kembali nilai perbandingan.")
        return

    # 3. Perbandingan Berpasangan Alternatif untuk Setiap Kriteria
    alternative_matrices = {
        'Kualitas': np.array([
            [1.0,  3.0,  5.0],
            [1/3,  1.0,  2.0],
            [1/5,  1/2,  1.0]
        ]),
        'Harga': np.array([
            [1.0,  1/3,  1/5],
            [3.0,  1.0,  1/2],
            [5.0,  2.0,  1.0]
        ]),
        'Pengiriman': np.array([
            [1.0,  2.0,  4.0],
            [1/2,  1.0,  2.0],
            [1/4,  1/2,  1.0]
        ]),
        'Layanan': np.array([
            [1.0,  5.0,  3.0],
            [1/5,  1.0,  1/2],
            [1/3,  2.0,  1.0]
        ])
    }
    
    # Dictionary untuk menyimpan bobot alternatif per kriteria
    alt_weights_per_crit = {}
    
    print_section("2. Analisis Alternatif per Kriteria")
    
    for crit in criteria:
        matrix = alternative_matrices[crit]
        weights = calculate_weights(matrix)
        lambda_max, cr, is_consistent = calculate_consistency(matrix, weights)
        
        alt_weights_per_crit[crit] = weights
        
        print(f"\n>>> KRITERIA: {crit.upper()}")
        df_alt_matrix = pd.DataFrame(matrix, index=alternatives, columns=alternatives)
        print("Matriks Perbandingan Berpasangan:")
        print(df_alt_matrix.round(3))
        print("Bobot Alternatif:")
        for alt, w in zip(alternatives, weights):
            print(f"  - {alt}: {w:.4f}")
        print(f"CR: {cr:.4f} -> {'KONSISTEN' if is_consistent else 'TIDAK KONSISTEN'}")
        
    # 4. Sintesis / Perhitungan Skor Akhir
    print_section("3. Sintesis dan Hasil Akhir")
    
    # Buat matriks skor alternatif (baris = alternatif, kolom = kriteria)
    synthesis_matrix = np.zeros((len(alternatives), len(criteria)))
    for j, crit in enumerate(criteria):
        synthesis_matrix[:, j] = alt_weights_per_crit[crit]
        
    df_synthesis = pd.DataFrame(synthesis_matrix, index=alternatives, columns=criteria)
    print("\nMatriks Sintesis (Bobot Alternatif per Kriteria):")
    print(df_synthesis.round(4))
    
    # Hitung skor akhir: perkalian dot antara matriks sintesis dan bobot kriteria
    final_scores = np.dot(synthesis_matrix, criteria_weights)
    
    df_final = pd.DataFrame({
        'Skor Akhir': final_scores,
        'Persentase': final_scores * 100
    }, index=alternatives)
    
    # Urutkan peringkat
    df_final = df_final.sort_values(by='Skor Akhir', ascending=False)
    
    print("\nHasil Peringkat Akhir:")
    print(df_final.round(4))
    
    best_alt = df_final.index[0]
    best_score = df_final.iloc[0]['Skor Akhir']
    print(f"\nKesimpulan: Alternatif terbaik yang direkomendasikan adalah **{best_alt}** dengan skor **{best_score:.4f}**.")

if __name__ == "__main__":
    main()
