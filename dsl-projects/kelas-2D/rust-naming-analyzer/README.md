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

- **Nama standar/praktik:** Rust Style Guide, Rust API Guidelines, dan RFC 430: Finalizing Naming Conventions.
- **Sumber referensi:**
  - https://doc.rust-lang.org/style-guide/
  - https://rust-lang.github.io/api-guidelines/naming.html
  - https://rust-lang.github.io/rfcs/0430-finalizing-naming-conventions.html
- **Ketentuan yang digunakan:** Konvensi casing identifier berdasarkan jenisnya. RFC 430 dan Rust API Guidelines C-CASE menjadi acuan utama untuk kategori dan pola penamaan. Rust Style Guide menjadi referensi gaya default Rust secara umum.
- **Alasan pemilihan acuan:** Sumber tersebut merupakan dokumentasi resmi proyek Rust dan menjelaskan konvensi yang digunakan untuk menjaga konsistensi serta keterbacaan kode.

### Tabel Konvensi Penamaan

| Jenis identifier | Konvensi | Contoh |
|---|---|---|
| Struct | `UpperCamelCase` | `UserAccount` |
| Enum | `UpperCamelCase` | `PaymentStatus` |
| Enum variant | `UpperCamelCase` | `PaymentSuccess` |
| Trait | `UpperCamelCase` | `Displayable` |
| Function | `snake_case` | `calculate_total` |
| Method | `snake_case` | `calculate_total` |
| Module | `snake_case` | `user_service` |
| Variable lokal | `snake_case` | `user_count` |
| Constant | `SCREAMING_SNAKE_CASE` | `MAX_SIZE` |
| Static | `SCREAMING_SNAKE_CASE` | `GLOBAL_CONFIG` |

Catatan: akronim pada `UpperCamelCase` ditulis sebagai satu kata, misalnya `Uuid`, bukan `UUID`. Pada `snake_case`, akronim ditulis dengan huruf kecil, misalnya `is_xid_start`. Rust API Guidelines juga merekomendasikan getter tanpa awalan `get_` pada umumnya, tetapi hal tersebut merupakan rekomendasi API dan bukan aturan casing wajib.

## 4. Rancangan DSL

Rust Naming Analyzer (RNA) menggunakan file konfigurasi berekstensi `.rna`. Pengguna menentukan target file Rust dan aturan casing untuk setiap jenis identifier melalui deklarasi `rule`.

Contoh konfigurasi:

```text
analyzer RustNamingAnalyzer {
    target "src/**/*.rs"

    rule struct: upper_camel
    rule enum: upper_camel
    rule enum_variant: upper_camel
    rule trait: upper_camel

    rule function: snake_case
    rule method: snake_case
    rule module: snake_case
    rule variable: snake_case

    rule constant: screaming_snake_case
    rule static: screaming_snake_case
}
```

Elemen sintaks:

| Elemen | Fungsi |
|---|---|
| `analyzer` | Mendefinisikan konfigurasi RNA. |
| Nama setelah `analyzer` | Nama konfigurasi. |
| `target` | Menentukan path atau pola file Rust yang dianalisis. |
| `rule` | Mendefinisikan aturan untuk suatu jenis identifier. |
| Jenis identifier | Menentukan kategori yang diperiksa. |
| Style | Menentukan pola casing yang diterapkan. |

Style yang tersedia adalah `upper_camel`, `snake_case`, dan `screaming_snake_case`. Cakupan awal meliputi struct, enum, enum variant, trait, function, method, module, variable lokal, constant, dan static.

## 5. Grammar DSL

Grammar ditulis menggunakan Lark pada file `grammar.lark`. Grammar memvalidasi bentuk deklarasi analyzer, target, jenis rule, dan style yang dikenal. Grammar awal disediakan pada file tersebut dan contoh konfigurasi tersedia di direktori `test_cases/`.

```
// Grammar awal untuk konfigurasi Rust Naming Analyzer (.rna).
// Validasi kecocokan style dan kelengkapan rule dilakukan pada semantic analysis.

start: analyzer

analyzer: "analyzer" NAME "{" statement* "}"

?statement: target_stmt
          | rule_stmt

target_stmt: "target" STRING
rule_stmt: "rule" KIND ":" STYLE

KIND: "struct"
    | "enum"
    | "enum_variant"
    | "trait"
    | "function"
    | "method"
    | "module"
    | "variable"
    | "constant"
    | "static"

STYLE: "upper_camel"
     | "snake_case"
     | "screaming_snake_case"

NAME: /[A-Za-z_][A-Za-z0-9_]*/
STRING: ESCAPED_STRING

%import common.ESCAPED_STRING
%import common.WS
%ignore WS
%ignore /#[^\n]*/
%ignore /\/\/[^\n]*/

```

Grammar hanya bertanggung jawab terhadap validitas sintaks. Kelengkapan dan konsistensi aturan diperiksa pada tahap semantic analysis.

## 6. Rules dan Semantic Analysis

Aturan casing default mengikuti tabel pada Bagian 3. Setelah konfigurasi berhasil diparsing, semantic analysis dirancang untuk melakukan pemeriksaan berikut:

1. Memastikan tidak ada rule ganda untuk jenis identifier yang sama.
2. Memastikan style yang dipilih sesuai dengan jenis identifier berdasarkan konvensi default RNA.
3. Memastikan seluruh kategori rule yang diwajibkan tersedia pada mode konfigurasi lengkap.
4. Memastikan deklarasi target tersedia sebelum analisis kode Rust dijalankan.

Perbedaan pemeriksaan:

- **Syntax validation:** dilakukan parser Lark untuk memastikan struktur konfigurasi sesuai grammar. Contohnya, `rule struct: upper_camel` diterima, sedangkan jenis `class` atau style `kebab_case` ditolak.
- **Semantic validation:** dilakukan setelah parsing untuk memeriksa makna dan konsistensi konfigurasi. Contohnya, `rule struct: snake_case` memiliki sintaks benar, tetapi tidak sesuai dengan konvensi default untuk struct.

Semantic validation tersebut merupakan rancangan perilaku yang perlu diterapkan pada implementasi Python.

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
2. Rust Project. Rust API Guidelines - Naming. https://rust-lang.github.io/api-guidelines/naming.html
3. Rust Project. RFC 430: Finalizing Naming Conventions. https://rust-lang.github.io/rfcs/0430-finalizing-naming-conventions.html
