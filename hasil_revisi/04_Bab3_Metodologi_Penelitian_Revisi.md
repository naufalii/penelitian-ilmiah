# BAB III
# METODOLOGI PENELITIAN

## 3.1 Sumber dan Karakteristik Data Penelitian
Metode kuantitatif eksperimental diterapkan dalam penelitian ini melalui pengujian langsung pada mesin basis data PostgreSQL 17.0. Data primer dikumpulkan dari hasil pengukuran waktu eksekusi kueri beserta ukuran fisik berkas indeks pada media penyimpanan. Seluruh baris uji dibangkitkan sendiri dalam bentuk data sintetis di lingkungan PostgreSQL tanpa mengambil rekaman produksi milik instansi atau perusahaan luar.

Pemilihan data sintetis bertumpu pada dua pertimbangan praktis:
1. **Perlindungan Privasi dan Kerahasiaan Data:**  
   Rekaman transaksi asli pada layanan pembayaran maupun platform *e-commerce* memuat identitas pelanggan dan rincian finansial yang dilindungi aturan privasi, sehingga datanya tidak terbuka untuk eksperimen akademik.
2. **Keterukuran dan Skalabilitas Pengujian:**  
   Pembuatan data melalui skrip memungkinkan jumlah baris serta sebaran nilai diatur sesuai kebutuhan eksperimen. Ukuran tabel dapat dinaikkan dari 100.000 menjadi 500.000 hingga 1.000.000 baris untuk mengamati perbandingan kinerja B-Tree dengan kompleksitas waktu $O(\log n)$ dan Hash Index dengan kompleksitas waktu $O(1)$.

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

Dari enam atribut pada Tabel 3.1, pemasangan B-Tree Index dan Hash Index diarahkan khusus ke kolom `kode_referensi` bertipe `VARCHAR(64)`. Pada operasional sistem OLTP sehari-hari, penelusuran bukti pembayaran oleh pengguna maupun administrator umumnya memakai nomor referensi unik melalui klausa kesetaraan nilai (`=`).

### 3.1.2 Skenario Volume Baris Data
Ukuran tabel dibagi ke dalam tiga tingkatan jumlah baris untuk melihat perubahan waktu baca dan pemakaian ruang indeks seiring pertambahan data:
1. **Skenario 100.000 Baris Data:** Mewakili kapasitas tabel transaksi pada tahap awal operasional aplikasi.
2. **Skenario 500.000 Baris Data:** Merepresentasikan akumulasi rekaman pembayaran pada beban kerja menengah.
3. **Skenario 1.000.000 Baris Data:** Menguji tabel berkapasitas besar untuk melihat ketahanan waktu baca B-Tree dengan kompleksitas waktu $O(\log n)$ dibandingkan Hash Index dengan kompleksitas waktu $O(1)$.

### 3.1.3 Variabel Penelitian
Variabel yang diamati dalam eksperimen ini terbagi atas tiga kelompok:
1. **Variabel Bebas (*Independent Variables*):**  
   Perlakuan yang diubah selama eksperimen mencakup kondisi indeks pada kolom `kode_referensi` (Tanpa Indeks / *Sequential Scan*, B-Tree Index, dan Hash Index) serta jumlah baris tabel (100.000, 500.000, dan 1.000.000 baris).
2. **Variabel Terikat (*Dependent Variables*):**  
   Hasil ukur yang dicatat pada tiap perlakuan meliputi waktu eksekusi kueri (*Execution Time*) dalam satuan milidetik (ms) dan ukuran fisik berkas indeks (*Index Size*) dalam satuan Megabyte (MB) atau byte.
3. **Variabel Kontrol (*Controlled Variables*):**  
   Faktor yang dijaga tetap sama sepanjang pengambilan data meliputi spesifikasi perangkat keras komputer uji, sistem operasi Windows 11 64-bit, versi DBMS PostgreSQL 17.0, skema tabel `transaksi_pembayaran`, serta sintaks kueri `SELECT`.

---

## 3.2 Alur Tahapan Penelitian
Pelaksanaan eksperimen dibagi menjadi enam tahap berurutan supaya seluruh prosedur dapat diulang dengan hasil yang konsisten. Urutan kerja penelitian digambarkan pada Gambar 3.1.

```
[Gambar 3.1 Diagram Alir Tahapan Penelitian]
(Posisi rujukan berkas gambar: image/3.2.jpg)
```

Uraian kegiatan pada tiap tahap dalam Gambar 3.1 adalah sebagai berikut:
1. **Identifikasi Masalah dan Studi Literatur:**  
   Tahap awal dimulai dari pengkajian artikel jurnal, prosiding, dan dokumentasi resmi PostgreSQL terkait masalah latensi kueri transaksional beserta cara kerja internal B-Tree dan Hash Index.
2. **Perancangan Skema Tabel Transaksional:**  
   Struktur tabel `transaksi_pembayaran` disusun di dalam PostgreSQL dengan pemilihan tipe data yang sesuai untuk mencatat riwayat pembayaran.
3. **Pembangkitan Data Sintetis (*Data Generation*):**  
   Tabel uji diisi baris buatan memakai fungsi bawaan `generate_series()` untuk masing-masing skenario 100.000, 500.000, dan 1.000.000 baris data.
4. **Implementasi Skenario Pengindeksan:**  
   Pada tiap tingkatan jumlah baris, tabel diuji bergiliran dalam tiga keadaan, yakni kondisi tanpa indeks (*Sequential Scan*), menggunakan B-Tree Index, lalu menggunakan Hash Index.
5. **Eksekusi Kueri Uji dan Pengukuran Metrik:**  
   Kueri pencocokan nilai pada kolom `kode_referensi` dijalankan melalui `EXPLAIN (ANALYZE, BUFFERS)` sebanyak 5 kali beruntun pada kondisi memori penyangga terisi (*warm cache*), dilanjutkan pembacaan ukuran berkas indeks melalui fungsi `pg_relation_size()`.
6. **Analisis Komparasi Hasil dan Penarikan Kesimpulan:**  
   Tahap akhir membandingkan rata-rata waktu eksekusi kueri, jumlah blok *buffer* yang diakses, serta rasio ukuran penyimpanan kedua indeks untuk menjawab rumusan masalah penelitian.

---

## 3.3 Prosedur Implementasi Lingkungan Uji dan Skenario Eksperimen
Bagian ini merinci penyiapan perangkat uji, pembuatan basis data dan tabel SQL, pengisian baris sintetis, hingga urutan eksekusi kueri pengambilan data.

### 3.3.1 Spesifikasi Lingkungan Pengujian
Seluruh proses pembangkitan baris data dan pembacaan kueri dikerjakan pada satu perangkat komputer yang sama tanpa menjalankan beban aplikasi berat lain di latar belakang. Spesifikasi perangkat keras dan perangkat lunak yang dipakai meliputi:
* **Prosesor (CPU):** AMD Ryzen 3 7320U
* **Memori (RAM):** 8 GB LPDDR5-5500
* **Media Penyimpanan:** 256 GB SSD M.2 PCIe NVMe
* **Sistem Operasi:** Windows 11 Home 64-bit
* **DBMS:** PostgreSQL 17.0
* **Aplikasi Klien Basis Data:** `psql` Command Line Interface dan pgAdmin 4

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

Kolom `kode_referensi` sengaja dibuat tanpa klausa `UNIQUE`. Apabila klausa `UNIQUE` dipasang, PostgreSQL otomatis membentuk indeks B-Tree bawaan pada kolom tersebut sehingga skenario tanpa indeks dan skenario Hash Index murni tidak bisa dijalankan dengan bersih.

### 3.3.3 Pembangkitan Skema Data Sintetis
Setelah tabel siap, baris transaksi buatan diisikan memakai gabungan fungsi `generate_series()`, `md5()`, dan `random()`. Nilai kolom `kode_referensi` dirangkai dari awalan teks `'TRX-'` yang disambung hasil perhitungan fungsi *hash* MD5 atas nomor urut baris, sehingga tiap baris dipastikan memegang kode yang berbeda.

Perintah SQL untuk mengisi 1.000.000 baris data sintetis ditulis sebagai berikut:

```sql
-- Mengosongkan isi tabel sebelum memulai skenario volume data baru
TRUNCATE TABLE transaksi_pembayaran RESTART IDENTITY;

-- Mengisi data sintetis untuk skenario 1.000.000 baris data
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

-- Memperbarui statistik tabel untuk Query Optimizer
VACUUM ANALYZE transaksi_pembayaran;
```

Pada skenario 100.000 dan 500.000 baris, angka batas atas di dalam `generate_series(1, n)` cukup diganti mengikuti jumlah baris sasaran. Setelah proses `INSERT` selesai, perintah `VACUUM ANALYZE` langsung dijalankan supaya statistik katalog tabel diperbarui sebelum *Query Planner* menyusun rencana eksekusi.

### 3.3.4 Implementasi Skenario Pengindeksan
Agar satu indeks tidak memengaruhi pemilihan jalur akses indeks lainnya, ketiga kondisi diuji bergantian dengan urutan berikut:

**1. Skenario A (Kondisi Tanpa Indeks / *Sequential Scan*)**  
Seluruh indeks sekunder pada kolom `kode_referensi` dihapus lebih dulu supaya eksekutor membaca tabel melalui pemindaian berurutan penuh:
```sql
DROP INDEX IF EXISTS idx_btree_kode_ref;
DROP INDEX IF EXISTS idx_hash_kode_ref;
```

**2. Skenario B (Implementasi B-Tree Index)**  
Indeks B-Tree dibuat pada kolom `kode_referensi` lalu diikuti pembaruan statistik tabel:
```sql
CREATE INDEX idx_btree_kode_ref 
ON transaksi_pembayaran USING btree (kode_referensi);

ANALYZE transaksi_pembayaran;
```

**3. Skenario C (Implementasi Hash Index)**  
Indeks B-Tree dihapus lebih dulu sebelum indeks Hash dibentuk pada kolom yang sama:
```sql
DROP INDEX IF EXISTS idx_btree_kode_ref;

CREATE INDEX idx_hash_kode_ref 
ON transaksi_pembayaran USING hash (kode_referensi);

ANALYZE transaksi_pembayaran;
```

### 3.3.5 Prosedur Pengujian dan Pengambilan Data
Pencarian diarahkan ke baris yang terletak tepat di urutan tengah (median) tabel pada masing-masing volume data supaya hasilnya tidak berat sebelah terhadap posisi blok awal atau akhir berkas *heap*:
* Skenario 100.000 baris: pencarian baris ke-50.000 (`TRX-` ditambah `md5('50000')`).
* Skenario 500.000 baris: pencarian baris ke-250.000 (`TRX-` ditambah `md5('250000')`).
* Skenario 1.000.000 baris: pencarian baris ke-500.000 (`TRX-` ditambah `md5('500000')`).

**1. Pengujian Waktu Eksekusi Kueri (*Execution Time*)**  
Kueri pencocokan nilai eksak dijalankan menggunakan perintah `EXPLAIN (ANALYZE, BUFFERS)`:
```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT
    id_transaksi, kode_referensi, id_pelanggan,
    nominal_bayar, status_transaksi, waktu_transaksi
FROM transaksi_pembayaran
WHERE kode_referensi = 'TRX-' || md5('500000');
```
Setiap kueri diulang 5 kali berturut-turut dalam keadaan *Shared Buffers* sudah terisi (*warm cache*). Angka yang dicatat meliputi rata-rata *Planning Time* (ms), *Execution Time* (ms), dan jumlah halaman memori yang terbaca pada indikator *Shared Buffers Hit*.

**2. Pengukuran Ukuran Fisik Berkas Indeks (*Index Size*)**  
Pemakaian ruang penyimpanan fisik masing-masing berkas indeks diperiksa melalui kueri katalog sistem berikut:
```sql
-- Mengukur ukuran berkas B-Tree Index (dijalankan pada Skenario B)
SELECT 
    pg_size_pretty(pg_relation_size('idx_btree_kode_ref')) AS ukuran_mb,
    pg_relation_size('idx_btree_kode_ref') AS ukuran_bytes;

-- Mengukur ukuran berkas Hash Index (dijalankan pada Skenario C)
SELECT 
    pg_size_pretty(pg_relation_size('idx_hash_kode_ref')) AS ukuran_mb,
    pg_relation_size('idx_hash_kode_ref') AS ukuran_bytes;
```

Hasil pencatatan waktu kueri, akses blok memori *buffer*, dan ukuran berkas indeks kemudian dimasukkan ke dalam tabel rekapitulasi sesuai format pada Tabel 3.2.

**Tabel 3.2 Format Tabel Rekapitulasi Hasil Pengujian Kinerja Indeks**

| Skenario Volume Data | Kondisi Indeks | Rata-rata Planning Time (ms) | Rata-rata Execution Time (ms) | Shared Buffers Hit (Blok) | Ukuran Indeks (MB / Bytes) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **100.000 Baris** | Tanpa Indeks (*Sequential Scan*) | ... | ... | ... | 0 MB |
| | B-Tree Index | ... | ... | ... | ... |
| | Hash Index | ... | ... | ... | ... |
| **500.000 Baris** | Tanpa Indeks (*Sequential Scan*) | ... | ... | ... | 0 MB |
| | B-Tree Index | ... | ... | ... | ... |
| | Hash Index | ... | ... | ... | ... |
| **1.000.000 Baris** | Tanpa Indeks (*Sequential Scan*) | ... | ... | ... | 0 MB |
| | B-Tree Index | ... | ... | ... | ... |
| | Hash Index | ... | ... | ... | ... |
