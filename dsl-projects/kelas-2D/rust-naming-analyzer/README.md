# Rust Naming Analyzer

## 1. Identitas Proyek

- **Nama DSL:** Rust Naming Analyzer
- **Nama Kelompok:** Masukkan Teks
- **Anggota Kelompok:**
  i. Muhammad Nafis Idris – 251524115
  ii. Muhammad Rifki Aunur Rahman – 251524116
- **Kelas:** 2D
- **Topik DSL:** Analisis dan validasi konvensi penamaan identifier pada bahasa pemrograman Rust.

## 2. Latar Belakang dan Tujuan

Penamaan identifier merupakan salah satu aspek penting dalam penulisan kode program karena berpengaruh terhadap keterbacaan dan konsistensi kode.

Bahasa pemrograman Rust memiliki konvensi penamaan yang berbeda berdasarkan jenis identifier, seperti struct, function, variable, dan constant.

Rust Naming Analyzer dikembangkan sebagai Domain-Specific Language (DSL) untuk mendefinisikan aturan penamaan dan memeriksa kesesuaiannya pada kode sumber Rust.

Tujuan pengembangan proyek ini adalah:
- Mendefinisikan aturan penamaan identifier Rust.
- Memvalidasi konfigurasi aturan melalui DSL.
- Memeriksa kesesuaian nama identifier dalam kode Rust.
- Menampilkan hasil analisis berupa informasi penamaan yang sesuai maupun yang melanggar aturan.

## 3. Praktik atau Standar Acuan

- **Nama standar/praktik:** Rust Style Guide dan Rust API Guidelines.
- **Sumber referensi:**
  - https://doc.rust-lang.org/style-guide/
  - https://rust-lang.github.io/api-guidelines/
- **Ketentuan yang digunakan:** Konvensi penamaan identifier berdasarkan jenisnya dalam bahasa Rust.
- **Alasan pemilihan acuan:** Kedua referensi tersebut berkaitan langsung dengan gaya penulisan dan konsistensi penamaan dalam pengembangan program Rust.

## 4. Rancangan DSL

Bagian ini akan menjelaskan karakteristik DSL, pengguna, ruang lingkup, serta rancangan sintaks untuk mendefinisikan aturan penamaan identifier Rust.

## 5. Grammar DSL

Grammar DSL akan dirancang menggunakan Lark dengan format grammar yang mendefinisikan struktur dan sintaks konfigurasi Rust Naming Analyzer.

## 6. Rules dan Semantic Analysis

Bagian ini akan menjelaskan aturan validasi penamaan identifier serta semantic analysis untuk memastikan konfigurasi DSL sesuai dengan ketentuan yang ditetapkan.

## 7. Implementasi

Implementasi DSL menggunakan Python dan Lark. Program akan membaca konfigurasi DSL, melakukan parsing, menjalankan validasi, dan menganalisis penamaan identifier dalam kode sumber Rust.

## 8. Pengujian

Pengujian akan mencakup:
- Test cases konfigurasi DSL valid.
- Test cases konfigurasi DSL tidak valid.
- Pengujian penamaan identifier Rust yang sesuai.
- Pengujian penamaan identifier Rust yang tidak sesuai.
- Dokumentasi hasil pengujian.

## 9. Kesimpulan

Bagian ini akan berisi kesimpulan berdasarkan hasil implementasi dan pengujian Rust Naming Analyzer.

## 10. Referensi

1. Rust Project. Rust Style Guide. https://doc.rust-lang.org/style-guide/
2. Rust Project. Rust API Guidelines. https://rust-lang.github.io/api-guidelines/
