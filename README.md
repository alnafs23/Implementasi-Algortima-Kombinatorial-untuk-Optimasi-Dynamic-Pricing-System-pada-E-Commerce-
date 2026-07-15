<div align="center">

# 💰 Implementasi Algoritma Kombinatorial untuk Optimasi Dynamic Pricing System pada E-Commerce

Riset & eksperimen komputasi yang menerapkan prinsip **kombinatorika (nCr & permutasi)** untuk memaksimalkan pendapatan pada sistem penetapan harga dinamis (*dynamic pricing*) e-commerce berskala besar.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?style=flat-square&logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/Status-Research%20Paper-blueviolet?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)


</div>

---

## 🎯 Latar Belakang

Platform e-commerce seperti Tokopedia, Shopee, dan Amazon perlu menyesuaikan harga ribuan produk secara **real-time** untuk merespons perubahan permintaan, stok, dan persaingan pasar. Menentukan kombinasi harga optimal antar produk merupakan **persoalan optimasi kombinatorial** dengan ruang pencarian yang tumbuh secara eksponensial — sehingga pendekatan *brute-force* menjadi tidak realistis untuk skenario berskala besar.

Penelitian ini merancang dan menguji **algoritma kombinatorial berbasis heuristik** yang memanfaatkan prinsip kombinasi (nCr), struktur data *priority queue* (heap), dan *caching*, untuk menemukan kombinasi harga dengan pendapatan tertinggi — secara cepat dan skalabel.

---

## 🧠 Landasan Matematis

Ruang pencarian kombinasi harga dibentuk menggunakan rumus kombinatorika klasik:

**Kombinasi** (urutan tidak diperhitungkan):

```
C(n, r) = n! / (r! (n − r)!)
```

**Permutasi** (urutan diperhitungkan):

```
P(n, r) = n! / (n − r)!
```

Fungsi objektif yang dimaksimalkan adalah **total pendapatan (Revenue)**:

```
Maximize R = Σ (pᵢ × dᵢ),  i = 1 ... n
```

di mana `pᵢ` adalah harga produk ke-*i* yang dipilih, dan `dᵢ` adalah estimasi permintaan produk ke-*i* berdasarkan data historis transaksi.

Untuk menghindari ledakan kombinatorial, digunakan **pendekatan heuristik** yang menekan kompleksitas waktu dari **O(mⁿ)** menjadi mendekati **O(n log r)**, melalui tiga strategi:

1. **Pembatasan ruang kombinasi** — hanya mempertimbangkan beberapa kandidat harga terbaik per kategori
2. **Priority Queue (Heap)** — menyimpan & mengambil kombinasi bernilai tertinggi secara efisien
3. **Caching** — menghindari evaluasi ulang terhadap kombinasi harga yang identik

---

## 🔬 Metodologi

Alur eksperimen dilakukan secara bertahap:

```
1. Input Data           → Muat dataset transaksi e-commerce (Kaggle, 2024)
2. Pra-pemrosesan       → Bersihkan duplikasi, nilai kosong, dan outlier harga
3. Algoritma Kombinatorial → Susun & evaluasi kombinasi harga per kategori produk
4. Evaluasi & Seleksi   → Simpan kombinasi terbaik dalam priority queue (heap)
5. Optimasi & Penyimpanan → Simpan hasil pendapatan maksimum
6. Analisis Kinerja     → Evaluasi peningkatan pendapatan, waktu eksekusi & skalabilitas
```

Eksperimen dijalankan menggunakan **Python** (VS Code) dengan pustaka `pandas`, `numpy`, `itertools`, `heapq`, `time`, dan `matplotlib`.

---

## 📊 Dataset

| Atribut | Keterangan |
|---|---|
| **Sumber** | [E-Commerce Transactions Dataset](https://www.kaggle.com) — Kaggle (2024) |
| **Jumlah data** | ±50.000 transaksi (diperluas hingga 100.000 baris untuk uji skalabilitas) |
| **Kolom** | `Transaction_ID`, `User_Name`, `Age`, `Country`, `Product_Category`, `Purchase_Amount`, `Payment_Method`, `Transaction_Date` |
| **Fokus analisis** | `Purchase_Amount` (dalam £) sebagai dasar evaluasi & kombinasi harga antar `Product_Category` |

File dataset: [`ecommerce_transactions.csv`](./ecommerce_transactions.csv)

---

## ⚙️ Cara Kerja Algoritma (`percobaan.py`)

1. **Pemrosesan data** — membaca CSV, mengonversi `Purchase_Amount` ke numerik, membuang baris tidak valid
2. **Baseline revenue** — menghitung total pendapatan aktual sebagai pembanding
3. **Eksplorasi kombinatorial** — untuk tiap kategori produk, ambil sampel kandidat harga lalu uji seluruh kombinasi 2-harga (`itertools.combinations`) untuk mencari pendapatan maksimum
4. **Uji skalabilitas** — ulangi proses pada ukuran dataset bertingkat (10.000 / 25.000 / 50.000 / 100.000 transaksi) untuk mengamati konsistensi performa
5. **Visualisasi** — plot hubungan antara ukuran dataset dan pendapatan optimal menggunakan `matplotlib`

---

## 📈 Hasil Eksperimen

Pengujian dilakukan pada dataset >100.000 transaksi:

| Metrik | Nilai |
|---|---|
| 💵 Pendapatan Baseline | **£25.157.990** |
| 🚀 Pendapatan Optimal | **£1.766** *(kombinasi 2 harga terbaik)* |
| ⏱️ Waktu Eksekusi | **44,27 ms** |
| 🏷️ Kombinasi Harga Terbaik | **£839,86** & **£926,61** |

> ℹ️ Pendapatan optimal di sini merepresentasikan hasil terbaik dari kombinasi *dua* nilai transaksi — tujuan eksperimen adalah mengukur **kecepatan & efektivitas algoritma dalam menemukan kombinasi bernilai tinggi**, bukan membandingkan total pendapatan secara langsung dengan baseline seluruh transaksi.

### Temuan Utama
- 📈 Grafik `Gambar 3.1` menunjukkan pendapatan optimal melonjak tajam pada 10.000–25.000 transaksi, lalu **melandai (saturasi)** setelah 50.000 transaksi
- ⚡ Waktu eksekusi hanya bertambah ±16 ms meski ukuran data meningkat 10×, membuktikan kompleksitas algoritma **mendekati linear — O(n log r)**
- 🎯 Sistem konsisten memilih kombinasi harga menengah–tinggi, mengindikasikan strategi maksimalisasi pendapatan yang efektif
- ✅ Waktu eksekusi di bawah 50 ms menjadikan pendekatan ini **layak untuk implementasi real-time**

---

## 🧱 Arsitektur Sistem (Konsep)

Penelitian ini juga membahas potensi integrasi hasil algoritma ke dalam arsitektur sistem yang lebih luas:

```
Dataset Transaksi → Pra-pemrosesan → Algoritma Kombinatorial (Heap + Caching)
        → Hasil Optimasi Harga → REST API → Integrasi Platform E-Commerce
```

Komponen pendukung skalabilitas: **REST API**, **caching**, dan **pemrosesan paralel (threading)**.

---

## 🧰 Tumpukan Teknologi

| Kebutuhan | Tools/Library |
|---|---|
| Bahasa | Python 3.x |
| Manipulasi Data | `pandas`, `numpy` |
| Algoritma Kombinatorial | `itertools` |
| Struktur Data Prioritas | `heapq` |
| Pengukuran Performa | `time` |
| Visualisasi | `matplotlib` |

---

## 🚀 Menjalankan Eksperimen

### Prasyarat
```bash
pip install pandas numpy matplotlib
```

### Jalankan skrip
```bash
python percobaan.py
```

Skrip akan menampilkan pendapatan baseline, pendapatan optimal, waktu eksekusi, kombinasi harga terbaik, serta menampilkan grafik peningkatan pendapatan terhadap ukuran dataset.

> Pastikan file [`ecommerce_transactions.csv`](./ecommerce_transactions.csv) berada di direktori yang sama dengan `percobaan.py`.

---

## 📁 Struktur Proyek

```
.
├── percobaan.py                  # Skrip eksperimen algoritma kombinatorial
├── ecommerce_transactions.csv    # Dataset transaksi e-commerce (Kaggle, 2024)
└── Makalah.pdf                   # Naskah lengkap penelitian (paper akademik)
```

---

## 📄 Makalah

Dokumentasi lengkap metodologi, kajian pustaka, hasil, serta analisis pembahasan dapat dibaca pada berkas [`Makalah.pdf`](./Makalah.pdf).

**Kata kunci:** Kombinatorial · Harga Dinamis · E-commerce · Optimasi · Struktur Data

---

## 🔭 Kesimpulan & Pengembangan Lanjutan

Eksperimen membuktikan bahwa prinsip **matematika diskrit** — khususnya kombinatorika — dapat diterapkan secara nyata untuk memperkuat performa sistem *dynamic pricing* pada platform e-commerce berbasis data besar dan real-time. Arah pengembangan lanjutan yang disarankan:

- 🔗 Integrasi dengan model **machine learning prediktif** untuk estimasi permintaan (*demand forecasting*) yang lebih adaptif
- 🌐 Implementasi penuh sebagai **REST API** produksi
- ⚡ Penerapan **pemrosesan paralel** yang lebih matang untuk kategori produk berskala sangat besar

---

## 📜 Lisensi

Proyek riset ini dipublikasikan untuk kepentingan akademik dan dapat digunakan secara bebas sebagai referensi pembelajaran, dengan tetap mencantumkan atribusi kepada penulis asli.

---

<div align="center">

Disusun sebagai kontribusi akademik dalam penerapan **matematika diskrit & struktur data** untuk sistem pengambilan keputusan real-time di industri e-commerce.

</div>
