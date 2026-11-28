# BAB III
# METODOLOGI PENELITIAN

## 3.1 Sumber dan Karakteristik Data Penelitian
Metode kuantitatif eksperimental diterapkan dalam penelitian ini melalui pengujian langsung pada mesin basis data PostgreSQL 17.0. Data primer dikumpulkan dari hasil pengukuran waktu eksekusi kueri beserta ukuran fisik berkas indeks pada media penyimpanan. Seluruh baris uji dibangkitkan sendiri dalam bentuk data sintetis di lingkungan PostgreSQL tanpa mengambil rekaman produksi milik instansi atau perusahaan luar.

Pemilihan data sintetis bertumpu pada dua pertimbangan praktis:
1. **Perlindungan Privasi dan Kerahasiaan Data:**  
   Rekaman transaksi asli pada layanan pembayaran maupun platform *e-commerce* memuat identitas pelanggan dan rincian finansial yang dilindungi aturan privasi, sehingga datanya tidak terbuka untuk eksperimen akademik.
2. **Keterukuran dan Skalabilitas Pengujian:**  
   Pembuatan data melalui skrip memungkinkan jumlah baris serta sebaran nilai diatur sesuai kebutuhan eksperimen. Ukuran tabel dapat dinaikkan dari 100.000 menjadi 500.000 hingga 1.000.000 baris untuk mengamati perbandingan kinerja indeks B-Tree dengan kompleksitas waktu $O(\log n)$ dan indeks *hash* dengan kompleksitas waktu $O(1)$.

### 3.1.1 Struktur Skema Tabel Transaksional
Untuk merepresentasikan aktivitas pembayaran daring, disusun sebuah tabel uji bernama `transaksi_pembayaran` yang menampung riwayat transaksi harian. Rincian nama kolom, tipe data, fungsi atribut, serta tingkat kardinalitasnya tercantum pada Tabel 3.1.

**Tabel 3.1 Struktur Atribut Tabel `transaksi_pembayaran`**

| Nama Kolom | Tipe Data | Keterangan Atribut | Tingkat Keunikan Data (Kardinalitas) |
| :--- | :--- | :--- | :--- |
| `id_transaksi` | `BIGSERIAL` | Kunci utama (*Primary Key*) sekaligus pengidentifikasi unik baris data | Sangat Tinggi (Unik 100%) |
| `kode_referensi` | `VARCHAR(64)` | Kode transaksi unik dari hasil fungsi *hash* kriptografis MD5 (kolom uji indeks) | Sangat Tinggi (Unik 100%) |
| `id_pelanggan` | `INTEGER` | Pengenal pelanggan yang melakukan transaksi | Menengah hingga Tinggi |
| `nominal_bayar` | `NUMERIC(12,2)` | Jumlah nominal pembayaran transaksi | Menengah |
| `status_transaksi` | `VARCHAR(20)` | Status verifikasi pembayaran (`BERHASIL`, `PENDING`, `GAGAL`) | Rendah (3 variasi nilai) |
| `waktu_transaksi` | `TIMESTAMP` | Tanggal dan waktu pencatatan transaksi | Tinggi |

Dari enam atribut pada Tabel 3.1, pemasangan indeks B-Tree dan indeks *hash* diarahkan khusus ke kolom `kode_referensi` bertipe `VARCHAR(64)` yang setiap nilainya memiliki panjang tetap 36 karakter dari gabungan awalan `'TRX-'` dan keluaran fungsi *hash* MD5. Pada operasional sistem OLTP sehari-hari, penelusuran bukti pembayaran oleh pengguna maupun administrator umumnya memakai nomor referensi unik melalui klausa kesetaraan nilai (`=`).

### 3.1.2 Skenario Volume Baris Data
Ukuran tabel dibagi ke dalam tiga tingkatan jumlah baris untuk melihat perubahan waktu baca dan pemakaian ruang indeks seiring pertambahan data:
1. **Skenario 100.000 Baris Data:** Mewakili kapasitas tabel transaksi pada tahap awal operasional aplikasi.
2. **Skenario 500.000 Baris Data:** Merepresentasikan akumulasi rekaman pembayaran pada beban kerja menengah.
3. **Skenario 1.000.000 Baris Data:** Menguji tabel berkapasitas besar untuk melihat ketahanan waktu baca indeks B-Tree dengan kompleksitas waktu $O(\log n)$ dibandingkan indeks *hash* dengan kompleksitas waktu $O(1)$.

### 3.1.3 Variabel Penelitian
Variabel yang diamati dalam eksperimen ini terbagi atas tiga kelompok:
1. **Variabel Bebas (*Independent Variables*):**  
   Perlakuan yang diubah selama eksperimen mencakup kondisi indeks pada kolom `kode_referensi` (Tanpa Indeks / *Sequential Scan*, indeks B-Tree, dan indeks *hash*) serta jumlah baris tabel (100.000, 500.000, dan 1.000.000 baris).
2. **Variabel Terikat (*Dependent Variables*) dan Metrik Pendukung:**  
   * **Variabel Terikat Utama:** Hasil ukur inti yang digunakan untuk menjawab rumusan masalah meliputi waktu eksekusi kueri (*Execution Time*) dalam satuan milidetik (ms) dan ukuran fisik berkas indeks (*Index Size*) dalam satuan Megabyte (MB) atau *byte* beserta proporsinya terhadap ukuran fisik tabel utama.
   * **Metrik Pendukung Diagnostik:** Indikator teknis pelengkap dari keluaran `EXPLAIN (ANALYZE, BUFFERS)` yang dicatat untuk memverifikasi perilaku *Query Optimizer* dan memori meliputi *Planning Time* (ms), *Shared Buffers Hit* (blok), *Shared Buffers Read* (blok), serta jalur akses eksekusi (*Scan Node*).
3. **Variabel Kontrol (*Controlled Variables*):**  
   Faktor yang dijaga tetap sama sepanjang pengambilan data meliputi spesifikasi perangkat keras komputer uji, sistem operasi Windows 11 Home 64-bit, versi DBMS PostgreSQL 17.0 beserta konfigurasi memorinya (`shared_buffers`, `work_mem`, `effective_cache_size`), penetapan eksekusi sesi tunggal (`max_parallel_workers_per_gather = 0`), klien eksekusi tunggal `psql` (*Command Line Interface*), skema tabel `transaksi_pembayaran`, *seed* pembangkit angka acak (`setseed(0.5)`), protokol pemanasan (*warm-up*) pada kondisi *warm cache*, serta sintaks kueri `SELECT`.

---

## 3.2 Alur Tahapan Penelitian
Pelaksanaan eksperimen dibagi menjadi enam tahap berurutan supaya seluruh prosedur dapat diulang dengan hasil yang konsisten. Urutan kerja penelitian digambarkan pada Gambar 3.1.

```
[Gambar 3.1 Diagram Alir Tahapan Penelitian]
(Posisi rujukan berkas gambar: image/3.2.jpg)
```

Uraian kegiatan pada tiap tahap dalam Gambar 3.1 adalah sebagai berikut:
1. **Identifikasi Masalah dan Studi Literatur:**  
   Tahap awal dimulai dari pengkajian artikel jurnal, prosiding, dan dokumentasi resmi PostgreSQL terkait masalah latensi kueri transaksional beserta cara kerja internal indeks B-Tree dan indeks *hash*.
2. **Perancangan Skema Tabel Transaksional:**  
   Struktur tabel `transaksi_pembayaran` disusun di dalam PostgreSQL dengan pemilihan tipe data yang sesuai untuk mencatat riwayat pembayaran.
3. **Pembangkitan Data Sintetis (*Data Generation*):**  
   Tabel uji diisi data sintetis memakai fungsi bawaan `generate_series()` dengan nilai *seed* acak terkunci (`setseed(0.5)`) untuk masing-masing skenario 100.000, 500.000, dan 1.000.000 baris data, diikuti pemeliharaan `VACUUM ANALYZE`.
4. **Implementasi Skenario Pengindeksan:**  
   Pada tiap tingkatan jumlah baris, tabel diuji bergiliran dalam tiga keadaan, yakni kondisi tanpa indeks (*Sequential Scan*), menggunakan indeks B-Tree, lalu menggunakan indeks *hash*.
5. **Eksekusi Kueri Uji dan Pengukuran Metrik:**  
   Pengujian dijalankan melalui klien `psql` pada mode *single-worker* (`max_parallel_workers_per_gather = 0`) terhadap 5 kunci sampel tetap pada posisi tersebar (1%, 25%, 50%, 75%, dan 99% dari volume data $N$). Setiap kunci melalui 2 kali eksekusi pemanasan (*warm-up*) yang dibuang lalu 5 kali eksekusi terukur menggunakan `EXPLAIN (ANALYZE, BUFFERS)` pada kondisi *warm cache*, dilanjutkan pembacaan ukuran berkas indeks dan tabel utama melalui fungsi `pg_relation_size()`.
6. **Analisis Komparasi Hasil dan Penarikan Kesimpulan:**  
   Tahap akhir menghitung rata-rata ($\bar{x}$) dan standar deviasi ($s$) waktu eksekusi kueri, persentase penurunan waktu (*speedup*), jalur akses (*Scan Node*), jumlah blok *Shared Buffers Hit* dan *Shared Buffers Read*, serta efisiensi dan rasio ukuran penyimpanan kedua indeks terhadap tabel utama untuk menjawab rumusan masalah penelitian.

---

## 3.3 Prosedur Implementasi Lingkungan Uji dan Skenario Eksperimen
Bagian ini merinci penyiapan perangkat uji beserta konfigurasi PostgreSQL, pembuatan basis data dan tabel SQL, pengisian data sintetis, urutan eksekusi kueri pengambilan data, hingga teknik analisis kuantitatif yang digunakan.

### 3.3.1 Spesifikasi Lingkungan Pengujian
Seluruh proses pembangkitan data sintetis dan pengambilan data pengujian dikerjakan pada satu perangkat komputer yang sama tanpa menjalankan beban aplikasi berat lain di latar belakang. Spesifikasi perangkat keras, perangkat lunak, dan parameter konfigurasi PostgreSQL yang dipakai meliputi:
* **Prosesor (CPU):** AMD Ryzen 3 7320U
* **Memori (RAM):** 8 GB LPDDR5-5500
* **Media Penyimpanan:** 256 GB SSD M.2 PCIe NVMe
* **Sistem Operasi:** Windows 11 Home 64-bit
* **DBMS:** PostgreSQL 17.0
* **Aplikasi Klien Pengujian Utama:** `psql` (*Command Line Interface*) — digunakan secara eksklusif selama seluruh proses eksekusi kueri dan pengambilan data agar bebas dari konsumsi memori tambahan antarmuka grafis pada perangkat RAM 8 GB.
* **Parameter Konfigurasi PostgreSQL 17.0 (`postgresql.conf`):**
  * `shared_buffers`: `[PERLU VERIFIKASI PENULIS: hasil SHOW shared_buffers]`
  * `work_mem`: `[PERLU VERIFIKASI PENULIS: hasil SHOW work_mem]`
  * `effective_cache_size`: `[PERLU VERIFIKASI PENULIS: hasil SHOW effective_cache_size]`
  * `max_parallel_workers_per_gather` (bawaan server): `[PERLU VERIFIKASI PENULIS: hasil SHOW max_parallel_workers_per_gather]`; pada setiap sesi pengujian ditetapkan secara eksplisit ke **`0`** (`SET max_parallel_workers_per_gather = 0;`) supaya *Sequential Scan*, indeks B-Tree, dan indeks *hash* berjalan setara secara *single-worker* (*apple-to-apple*).

### 3.3.2 Pembuatan Basis Data dan Tabel Transaksional
Tahap persiapan diawali dengan membuat basis data khusus pengujian beserta tabel `transaksi_pembayaran` melalui perintah SQL berikut:

```sql
-- 1. Membuat basis data khusus pengujian
CREATE DATABASE db_riset_indeks;

-- 2. Membuat tabel transaksi_pembayaran
CREATE TABLE transaksi_pembayaran (
    id_transaksi BIGSERIAL PRIMARY KEY,
    kode_referensi VARCHAR(64) NOT NULL,
    id_pelanggan INTEGER NOT NULL,
    nominal_bayar NUMERIC(12, 2) NOT NULL,
    status_transaksi VARCHAR(20) NOT NULL,
    waktu_transaksi TIMESTAMP NOT NULL
);
```

Kolom `kode_referensi` sengaja dibuat tanpa klausa `UNIQUE`. Apabila klausa `UNIQUE` dipasang, PostgreSQL otomatis membentuk indeks B-Tree bawaan pada kolom tersebut sehingga skenario tanpa indeks dan skenario indeks *hash* murni tidak bisa dijalankan dengan bersih. Adapun kendala `PRIMARY KEY` pada kolom `id_transaksi` memang membentuk indeks B-Tree bawaan (`transaksi_pembayaran_pkey`), tetapi indeks tersebut tidak terlibat dalam eksekusi kueri pencarian kolom `kode_referensi` dan tidak ikut terhitung saat pengukuran ukuran berkas indeks sekunder melalui fungsi `pg_relation_size('idx_...')`.

### 3.3.3 Pembangkitan Skema Data Sintetis
Setelah tabel siap, data sintetis diisikan memakai gabungan fungsi `generate_series()`, `md5()`, dan `random()`. Nilai kolom `kode_referensi` dirangkai dari awalan teks `'TRX-'` yang disambung hasil perhitungan fungsi *hash* MD5 atas nomor urut baris, sehingga tiap baris dipastikan memegang kode unik sepanjang 36 karakter.

Perintah SQL untuk mengisi 1.000.000 baris data sintetis ditulis sebagai berikut:

```sql
-- 1. Menghapus indeks sekunder sebelum mengisi skenario volume data baru
DROP INDEX IF EXISTS idx_btree_kode_ref;
DROP INDEX IF EXISTS idx_hash_kode_ref;

-- 2. Mengosongkan isi tabel dan mengunci seed acak demi reproduksibilitas
TRUNCATE TABLE transaksi_pembayaran RESTART IDENTITY;
SELECT setseed(0.5);

-- 3. Mengisi data sintetis untuk skenario 1.000.000 baris data
INSERT INTO transaksi_pembayaran (
    kode_referensi,
    id_pelanggan,
    nominal_bayar,
    status_transaksi,
    waktu_transaksi
)
SELECT
    'TRX-' || md5(i::text) AS kode_referensi,
    (floor(random() * 50000) + 1)::int AS id_pelanggan,
    round((random() * 990000 + 10000)::numeric, 2) AS nominal_bayar,
    (ARRAY['BERHASIL', 'PENDING', 'GAGAL'])[floor(random() * 3) + 1]
        AS status_transaksi,
    TIMESTAMP '2026-01-01 00:00:00' + (random() * (INTERVAL '300 days'))
        AS waktu_transaksi
FROM generate_series(1, 1000000) AS s(i);

-- 4. Memperbarui statistik katalog, visibility map, dan hint bits tabel
VACUUM ANALYZE transaksi_pembayaran;
```

Penghapusan indeks sekunder sebelum `TRUNCATE` memastikan tidak ada indeks dari skenario volume sebelumnya yang tetap aktif ketika proses `INSERT` berjalan. Pemanggilan `SELECT setseed(0.5);` menjaga deret angka acak fungsi `random()` bersifat deterministik apabila eksperimen direplikasi. Pada skenario 100.000 dan 500.000 baris, angka batas atas di dalam `generate_series(1, n)` diganti mengikuti jumlah baris sasaran. Setelah proses `INSERT` selesai, perintah `VACUUM ANALYZE` langsung dijalankan untuk memperbarui statistik katalog `pg_statistic`, membangun *visibility map*, serta menetapkan *hint bits* pada halaman *heap* sebelum *Query Planner* menyusun rencana eksekusi.

### 3.3.4 Implementasi Skenario Pengindeksan
Agar satu indeks tidak memengaruhi pemilihan jalur akses indeks lainnya, ketiga kondisi diuji bergantian dengan urutan berikut:

**1. Skenario A (Kondisi Tanpa Indeks / *Sequential Scan*)**  
Seluruh indeks sekunder pada kolom `kode_referensi` dihapus lebih dulu lalu statistik tabel diperbarui supaya eksekutor membaca tabel melalui pemindaian berurutan penuh:
```sql
DROP INDEX IF EXISTS idx_btree_kode_ref;
DROP INDEX IF EXISTS idx_hash_kode_ref;

ANALYZE transaksi_pembayaran;
```

**2. Skenario B (Implementasi Indeks B-Tree)**  
Indeks B-Tree dibuat pada kolom `kode_referensi` lalu diikuti pembaruan statistik tabel:
```sql
CREATE INDEX idx_btree_kode_ref 
ON transaksi_pembayaran USING btree (kode_referensi);

ANALYZE transaksi_pembayaran;
```

**3. Skenario C (Implementasi Indeks *Hash*)**  
Indeks B-Tree dihapus lebih dulu sebelum indeks *hash* dibentuk pada kolom yang sama:
```sql
DROP INDEX IF EXISTS idx_btree_kode_ref;

CREATE INDEX idx_hash_kode_ref 
ON transaksi_pembayaran USING hash (kode_referensi);

ANALYZE transaksi_pembayaran;
```

### 3.3.5 Prosedur Pengujian dan Pengambilan Data
Untuk memperoleh pengukuran yang representatif terhadap variasi lintasan halaman daun indeks B-Tree serta distribusi keranjang (*bucket*) indeks *hash*—termasuk potensi benturan (*hash collision*) maupun halaman luapan—pengujian dilakukan terhadap **5 kunci sampel tetap pada posisi persentil tersebar (1%, 25%, 50%, 75%, dan 99% dari total volume baris $N$)** pada masing-masing skenario volume:
* **Skenario 100.000 baris:** nomor urut baris `1000`, `25000`, `50000`, `75000`, dan `99000` (`'TRX-' || md5('<nomor>')`).
* **Skenario 500.000 baris:** nomor urut baris `5000`, `125000`, `250000`, `375000`, dan `495000` (`'TRX-' || md5('<nomor>')`).
* **Skenario 1.000.000 baris:** nomor urut baris `10000`, `250000`, `500000`, `750000`, dan `990000` (`'TRX-' || md5('<nomor>')`).

**1. Pengujian Waktu Eksekusi Kueri (*Execution Time*)**  
Sebelum pengujian dimulai pada sesi `psql`, paralelisme kueri dinonaktifkan melalui `SET max_parallel_workers_per_gather = 0;` agar *Sequential Scan*, indeks B-Tree, dan indeks *hash* berjalan setara secara *single-worker*. Kueri pencocokan nilai eksak kemudian dijalankan menggunakan `EXPLAIN (ANALYZE, BUFFERS)`:
```sql
-- Menonaktifkan parallel worker agar perbandingan berjalan single-worker
SET max_parallel_workers_per_gather = 0;

-- Contoh pengujian salah satu kunci sampel (persentil 50% pada 1.000.000 baris)
-- Jalankan 2x warm-up (hasil dibuang), diikuti 5x eksekusi terukur
-- Ulangi pola yang sama untuk seluruh 5 kunci sampel (1%, 25%, 50%, 75%, 99%)
EXPLAIN (ANALYZE, BUFFERS)
SELECT
    id_transaksi, kode_referensi, id_pelanggan,
    nominal_bayar, status_transaksi, waktu_transaksi
FROM transaksi_pembayaran
WHERE kode_referensi = 'TRX-' || md5('500000');
```
Fungsi `md5()` pada PostgreSQL bersifat `IMMUTABLE`, sehingga ekspresi `'TRX-' || md5('500000')` dievaluasi satu kali sebagai konstanta pada tahap *planning* (*constant folding*) dan tidak dieksekusi ulang pada setiap baris tabel; hal tersebut diverifikasi langsung melalui baris `Index Cond` atau `Filter` pada keluaran rencana eksekusi.

Pada setiap kunci sampel, pengujian diawali dengan **2 kali eksekusi pemanasan (*warm-up*) yang hasilnya dibuang** untuk memastikan halaman target telah masuk ke dalam kondisi *warm cache*, dilanjutkan **5 kali eksekusi terukur** secara berurutan (sehingga diperoleh $5 \text{ kunci} \times 5 \text{ pengulangan} = 25$ data ukur per kombinasi skenario volume dan kondisi indeks). Indikator yang dicatat dari setiap eksekusi terukur meliputi jalur akses eksekusi (*Scan Node*), *Planning Time* (ms), *Execution Time* (ms), *Shared Buffers Hit* (blok), dan *Shared Buffers Read* (blok).

**2. Pengukuran Ukuran Fisik Tabel Utama dan Berkas Indeks (*Index Size*)**  
Pemakaian ruang penyimpanan fisik tabel utama (sebagai pembanding proporsi *overhead* ruang indeks) serta masing-masing berkas indeks diperiksa melalui kueri katalog sistem berikut:
```sql
-- Mengukur ukuran fisik tabel utama pada setiap skenario volume
SELECT
    pg_size_pretty(pg_relation_size('transaksi_pembayaran'))
        AS ukuran_terformat,
    pg_relation_size('transaksi_pembayaran') AS ukuran_bytes;

-- Mengukur ukuran berkas indeks B-Tree (dijalankan pada Skenario B)
SELECT
    pg_size_pretty(pg_relation_size('idx_btree_kode_ref'))
        AS ukuran_terformat,
    pg_relation_size('idx_btree_kode_ref') AS ukuran_bytes;

-- Mengukur ukuran berkas indeks hash (dijalankan pada Skenario C)
SELECT
    pg_size_pretty(pg_relation_size('idx_hash_kode_ref'))
        AS ukuran_terformat,
    pg_relation_size('idx_hash_kode_ref') AS ukuran_bytes;
```

Hasil pencatatan jalur akses, waktu perencanaan, rata-rata dan standar deviasi waktu eksekusi kueri, akses blok memori (*Shared Buffers Hit* dan *Shared Buffers Read*), serta ukuran berkas indeks kemudian dimasukkan ke dalam tabel rekapitulasi sesuai format pada Tabel 3.2. Ukuran fisik tabel utama `transaksi_pembayaran` pada tiap volume 100.000, 500.000, dan 1.000.000 baris dicatat terpisah sebagai dasar perhitungan rasio ruang simpan indeks.

**Tabel 3.2 Format Tabel Rekapitulasi Hasil Pengujian Kinerja Indeks**

| Skenario Volume Data | Kondisi Indeks | Jalur Akses (*Scan Node*) | Rata-rata *Planning Time* (ms) | Rata-rata ± SD *Execution Time* (ms) | *Shared Buffers Hit* (Blok) | *Shared Buffers Read* (Blok) | Ukuran Indeks (MB / *byte*) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **100.000 Baris** | Tanpa Indeks (*Sequential Scan*) | ... | ... | ... | ... | ... | 0 MB |
| | Indeks B-Tree | ... | ... | ... | ... | ... | ... |
| | Indeks *Hash* | ... | ... | ... | ... | ... | ... |
| **500.000 Baris** | Tanpa Indeks (*Sequential Scan*) | ... | ... | ... | ... | ... | 0 MB |
| | Indeks B-Tree | ... | ... | ... | ... | ... | ... |
| | Indeks *Hash* | ... | ... | ... | ... | ... | ... |
| **1.000.000 Baris** | Tanpa Indeks (*Sequential Scan*) | ... | ... | ... | ... | ... | 0 MB |
| | Indeks B-Tree | ... | ... | ... | ... | ... | ... |
| | Indeks *Hash* | ... | ... | ... | ... | ... | ... |

### 3.3.6 Teknik Analisis Data
Data hasil pengujian pada Tabel 3.2 dianalisis secara kuantitatif deskriptif melalui empat langkah perhitungan berikut:

1. **Rata-rata ($\bar{x}$) dan Standar Deviasi ($s$) Waktu Eksekusi:**  
   Untuk setiap kombinasi volume data dan kondisi indeks, rata-rata dan sebaran simpangan waktu eksekusi dihitung dari $m = 25$ hasil eksekusi terukur ($5 \text{ kunci sampel} \times 5 \text{ pengulangan}$ pasca *warm-up*):
   $$\bar{x} = \frac{1}{m} \sum_{k=1}^{m} t_k$$
   $$s = \sqrt{\frac{1}{m - 1} \sum_{k=1}^{m} (t_k - \bar{x})^2}$$
   dengan $t_k$ menyatakan *Execution Time* pada pengukuran ke-$k$ dalam satuan milidetik (ms). Nilai standar deviasi $s$ digunakan untuk menilai kestabilan pengukuran serta mengidentifikasi potensi fluktuasi latar belakang sistem operasi.

2. **Persentase Penurunan Waktu dan Faktor Percepatan (*Speedup*):**  
   Besarnya peningkatan kecepatan pembacaan dihitung dengan membandingkan rata-rata waktu eksekusi kondisi indeks terhadap kondisi tanpa indeks (*Sequential Scan*), serta perbandingan langsung antara indeks *hash* dan indeks B-Tree:
   $$\text{Penurunan Waktu (\%)} = \frac{\bar{x}_{\text{dasar}} - \bar{x}_{\text{pembanding}}}{\bar{x}_{\text{dasar}}} \times 100\%$$
   $$\text{Speedup} = \frac{\bar{x}_{\text{dasar}}}{\bar{x}_{\text{pembanding}}}$$

3. **Efisiensi Ruang Penyimpanan dan Rasio Ukuran Indeks terhadap Tabel Utama:**  
   Selisih efisiensi pemakaian ruang antara indeks *hash* dan indeks B-Tree serta proporsi beban penyimpanan indeks terhadap berkas tabel utama `transaksi_pembayaran` dihitung menggunakan satuan *byte* dari `pg_relation_size()`:
   $$\text{Penghematan Ruang (\%)} = \frac{S_{\text{B-Tree}} - S_{\text{Hash}}}{S_{\text{B-Tree}}} \times 100\%$$
   $$\text{Rasio Ukuran Indeks (\%)} = \frac{S_{\text{indeks}}}{S_{\text{tabel}}} \times 100\%$$
   dengan $S_{\text{B-Tree}}$, $S_{\text{Hash}}$, dan $S_{\text{tabel}}$ masing-masing menunjukkan ukuran fisik dalam satuan *byte*.

4. **Analisis Diagnostik Jalur Akses dan Blok Memori:**  
   Kesesuaian *Scan Node* aktual (`Seq Scan` vs `Index Scan`) bersama perbandingan jumlah blok *Shared Buffers Hit* dan *Shared Buffers Read* dianalisis untuk menjelaskan faktor teknis di balik perbedaan waktu eksekusi pada Bab IV.
