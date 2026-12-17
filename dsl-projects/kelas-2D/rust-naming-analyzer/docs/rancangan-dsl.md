# Rancangan DSL Rust Naming Analyzer

## 1. Gambaran Umum

Rust Naming Analyzer (RNA) adalah DSL konfigurasi untuk menentukan konvensi penamaan identifier yang akan digunakan saat memeriksa kode sumber Rust. Pengguna menulis konfigurasi berekstensi `.rna`. Parser membaca konfigurasi tersebut, kemudian tahap semantic analysis memeriksa konsistensi dan kelengkapan aturannya. Setelah itu, program analyzer dapat menggunakan konfigurasi untuk memeriksa identifier pada kode Rust.

## 2. Tujuan

- Menyediakan cara deklaratif untuk menentukan aturan penamaan identifier Rust.
- Memisahkan konfigurasi aturan dari kode program analyzer.
- Memvalidasi struktur konfigurasi sebelum konfigurasi digunakan.
- Menjadi dasar pemeriksaan nama identifier pada source code Rust.

## 3. Pengguna dan Ruang Lingkup

Pengguna yang dituju adalah mahasiswa atau pengembang yang ingin memeriksa konsistensi nama identifier pada proyek Rust.

Cakupan aturan awal:

- `struct`
- `enum`
- `enum_variant`
- `trait`
- `function`
- `method`
- `module`
- `variable`
- `constant`
- `static`

Field pada struct, macro, crate, type parameter, lifetime, dan identifier khusus lainnya belum menjadi jenis rule tersendiri pada versi awal ini. Penambahan kategori tersebut dapat dilakukan setelah parser dan analyzer dasar terintegrasi.

## 4. Konvensi Penamaan Acuan

| Jenis identifier | Konvensi default | Contoh |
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

Tabel ini menggunakan konvensi casing yang dijelaskan RFC 430 dan Rust API Guidelines C-CASE. Dalam implementasi, `upper_camel` dipakai sebagai nama style DSL untuk konvensi `UpperCamelCase`.

Catatan tambahan dari acuan:

- Akronim dalam `UpperCamelCase` diperlakukan sebagai satu kata, misalnya `Uuid`, bukan `UUID`.
- Akronim dalam `snake_case` ditulis dengan huruf kecil, misalnya `is_xid_start`.
- Getter umumnya tidak menggunakan awalan `get_`; misalnya `user.name()` lebih sesuai daripada `user.get_name()`. Ini adalah rekomendasi API, bukan larangan sintaks Rust.
- Konvensi ini merupakan default style dan panduan konsistensi. Proyek dapat memiliki kebutuhan khusus, sehingga RNA pada versi awal menerapkan aturan default yang dipilih dalam konfigurasi.

## 5. Bentuk Sintaks DSL

Contoh konfigurasi lengkap:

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

Penjelasan elemen:

| Elemen | Fungsi |
|---|---|
| `analyzer` | Membuka deklarasi konfigurasi RNA. |
| `RustNamingAnalyzer` | Nama konfigurasi yang ditentukan pengguna. |
| `target` | Menentukan path atau pola file Rust yang menjadi target analisis. |
| `rule` | Mendefinisikan aturan untuk satu jenis identifier. |
| Jenis identifier | Memilih kategori yang akan diperiksa. |
| Style | Menentukan pola casing yang digunakan. |

Style yang tersedia pada versi awal:

- `upper_camel`
- `snake_case`
- `screaming_snake_case`

## 6. Grammar dan Parsing

Grammar ditulis dalam format Lark pada file `grammar.lark`. Grammar memeriksa struktur deklarasi analyzer, target, jenis rule, dan style yang dikenal. Komentar yang diawali `#` atau `//` diabaikan oleh lexer.

Grammar sengaja tidak memaksa semua rule harus muncul dan tidak menentukan apakah style cocok dengan jenis identifier. Dengan demikian, parser hanya bertanggung jawab atas validitas sintaks, sedangkan semantic analyzer memeriksa aturan yang lebih bermakna.

## 7. Semantic Analysis yang Direncanakan

Semantic analyzer setidaknya memeriksa:

1. Tidak ada deklarasi rule ganda untuk jenis identifier yang sama.
2. Setiap jenis identifier menggunakan style default yang sesuai dengan tabel konvensi RNA.
3. Konfigurasi lengkap memuat semua jenis rule yang diwajibkan oleh mode default.
4. Deklarasi `target` tersedia sebelum analyzer dijalankan.

Contoh konfigurasi berikut lolos parsing tetapi harus gagal pada semantic analysis karena style `struct` tidak sesuai dengan konvensi default:

```text
analyzer InvalidStructRule {
    target "src/**/*.rs"
    rule struct: snake_case
}
```

Daftar pemeriksaan di atas adalah rancangan perilaku yang perlu disepakati dan diimplementasikan bersama. Grammar tidak dengan sendirinya menjalankan pemeriksaan semantic tersebut.

## 8. Batasan Versi Awal

- DSL baru mengatur tiga pilihan casing.
- Target file menggunakan string path atau glob; resolusi glob dilakukan oleh program Python, bukan grammar.
- Grammar belum menganalisis kode Rust.
- Pemeriksaan identifier pada source code memerlukan tahap implementasi terpisah, misalnya dengan Tree-sitter Rust.
- Pengecualian khusus Rust seperti raw identifier dan nama yang dihasilkan macro belum ditangani dalam rancangan awal.

## 9. Referensi

1. Rust Project. [Rust Style Guide](https://doc.rust-lang.org/style-guide/).
2. Rust Project. [Rust API Guidelines - Naming](https://rust-lang.github.io/api-guidelines/naming.html).
3. Rust Project. [RFC 430: Finalizing Naming Conventions](https://rust-lang.github.io/rfcs/0430-finalizing-naming-conventions.html).
