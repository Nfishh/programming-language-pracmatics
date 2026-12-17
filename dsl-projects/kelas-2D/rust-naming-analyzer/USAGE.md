# Menjalankan Rust Naming Analyzer

## Instalasi (Windows PowerShell)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Menjalankan analyzer

```powershell
python main.py examples/rules.rna
```

Path `target` di file `.rna` dihitung relatif terhadap folder file konfigurasi. Untuk mewajibkan seluruh sepuluh kategori rule, tambahkan `--strict`:

```powershell
python main.py examples/rules.rna --strict
```

Exit code: `0` berarti tidak ada pelanggaran, `1` berarti ditemukan pelanggaran penamaan, dan `2` berarti konfigurasi/analisis gagal.

## Menjalankan pengujian

```powershell
python -m pytest -q
python test_grammar.py
```

`test_grammar.py` merupakan pengujian grammar yang sudah ada di proyek awal. Pengujian unit implementasi baru ditempatkan di `tests/`.
