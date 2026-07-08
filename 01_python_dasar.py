# 01_python_dasar.py
# Belajar Dasar Python untuk AI Engineering


def main():
    print("--- 1. List & Slicing ---")
    # List sering digunakan untuk menyimpan sekumpulan data atau token
    buah = ["Apel", "Jeruk", "Mangga", "Pisang", "Anggur"]
    print(f"Daftar buah: {buah}")
    print(f"Daftar 3 buah pertama: {buah[:3]}")  # Slicing

    print("\n--- 2. Dictionary ---")
    # Dictionary adalah format kunci utama dalam AI (seperti JSON dari API)
    model_info = {
        "nama": "GPT-4",
        "developer": "OpenAI",
        "kemampuan": ["Coding", "Menulis", "Analisa"],
    }
    print(f"Nama Model: {model_info['nama']}")
    print(f"Skill utama: {model_info['kemampuan'][0]}")

    print("\n--- 3. List Comprehension ---")
    # Cara cepat untuk memproses data dalam satu baris
    angka = [1, 2, 3, 4, 5]
    kuadrat = [x**2 for x in angka]
    print(f"Angka asli: {angka}")
    print(f"Angka kuadrat: {kuadrat}")

    print("\n--- 4. Fungsi & Penanganan Data ---")

    # Fungsi untuk membersihkan teks sederhana (preprocess dasar AI)
    def bersihkan_teks(teks):
        return teks.strip().lower()

    input_user = "  Halo, Saya sedang Belajar AI!  "
    print(f"Input asli: '{input_user}'")
    print(f"Hasil bersih: '{bersihkan_teks(input_user)}'")


if __name__ == "__main__":
    main()
