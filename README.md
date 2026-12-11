# Pengelompokan Performa Belajar Mahasiswa Menggunakan K-Means

Project Python sederhana untuk mengelompokkan data mahasiswa berdasarkan kebiasaan belajar dan hasil akademik menggunakan algoritma K-Means.

## Tujuan

Project ini mengelompokkan mahasiswa ke dalam tiga kategori berdasarkan kemiripan data:

- Performa Rendah
- Performa Sedang
- Performa Tinggi

Kategori tersebut merupakan interpretasi dari hasil cluster berdasarkan rata-rata nilai ujian. K-Means sendiri tidak mengetahui arti kategori sejak awal.

## Dataset

File dataset/data_mahasiswa.csv berisi 120 baris data simulasi. Data dibuat untuk kebutuhan latihan, bukan data asli mahasiswa.

Kolom dataset:

| Kolom | Keterangan |
|---|---|
| student_id | Kode mahasiswa |
| study_hours | Jam belajar per hari |
| attendance | Persentase kehadiran |
| assignments_completed | Jumlah tugas yang diselesaikan |
| previous_score | Nilai sebelumnya |
| exam_score | Nilai ujian |

## Teknologi

- Python
- Pandas untuk membaca dan mengolah dataset
- Scikit-learn untuk StandardScaler, K-Means, dan Silhouette Score
- Matplotlib untuk membuat grafik

## Struktur Folder

```
MECHINE_LEARN/
├── dataset/
│   └── data_mahasiswa.csv
├── output/
├── main.py
├── requirements.txt
└── README.md
```

Folder output akan terisi otomatis setelah program dijalankan.

## Cara Menjalankan

1. Pastikan Python sudah terpasang.
2. Buka terminal pada folder project.
3. Install library:

```bash
pip install -r requirements.txt
```

4. Jalankan program:

```bash
python main.py
```

## Alur Program

1. Program membaca dataset CSV.
2. Program memilih lima fitur yang digunakan dalam pengelompokan.
3. Nilai kosong pada fitur numerik diisi menggunakan nilai median.
4. StandardScaler menyamakan skala fitur agar fitur dengan angka besar tidak mendominasi perhitungan jarak.
5. Elbow Method menghitung inertia untuk beberapa pilihan jumlah cluster dan menyimpan grafiknya.
6. K-Means membagi data menjadi tiga cluster.
7. Program mengurutkan cluster berdasarkan rata-rata nilai ujian, lalu memberi label performa rendah, sedang, dan tinggi.
8. Silhouette Score menghitung seberapa baik data berada dalam cluster masing-masing.
9. Program menyimpan hasil dan grafik ke folder output.

## File Output

- hasil_clustering.csv berisi data awal, nomor cluster, dan kategori performa.
- ringkasan_cluster.csv berisi rata-rata fitur dan jumlah mahasiswa per kategori.
- elbow_method.png berisi grafik Elbow Method.
- hasil_cluster.png berisi grafik jam belajar terhadap nilai ujian berdasarkan kategori cluster.

## Penjelasan Algoritma

K-Means merupakan algoritma unsupervised learning. Algoritma ini mengelompokkan data berdasarkan kedekatan jarak antar data. Parameter n_clusters=3 menentukan jumlah kelompok yang dibuat.

Elbow Method membantu membandingkan inertia pada beberapa jumlah cluster. Titik perubahan penurunan inertia yang mulai melandai dapat menjadi pertimbangan dalam memilih jumlah cluster. Pada project ini, jumlah cluster ditetapkan tiga agar hasilnya mudah dipelajari dan dibandingkan.

Silhouette Score memiliki rentang -1 sampai 1. Nilai yang semakin mendekati 1 menunjukkan pemisahan cluster yang semakin baik. Nilai mendekati 0 menunjukkan beberapa cluster saling berdekatan, sedangkan nilai negatif menunjukkan kemungkinan data masuk ke cluster yang kurang tepat.

## Batasan Project

Dataset bersifat simulasi. Hasil pengelompokan hanya menggambarkan pola pada dataset latihan dan tidak digunakan untuk mengambil keputusan akademik nyata. Kategori performa dibuat setelah proses clustering berdasarkan rata-rata nilai ujian, bukan label yang dipelajari oleh K-Means.
