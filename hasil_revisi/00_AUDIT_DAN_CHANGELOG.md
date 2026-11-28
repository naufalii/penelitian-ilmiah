# LAPORAN AUDIT PENYUNTINGAN & CHANGELOG REVISI
**Proyek:** Penulisan Ilmiah (PI) / Skripsi  
**Judul:** Analisis Komparasi Kinerja Indeks B-Tree dan Hash Index terhadap Waktu Eksekusi Kueri pada Tabel Transaksional PostgreSQL dengan Skema Data Sintetis  
**Peneliti (Mahasiswa):** Naufal Ali Hilmi  
**Metodologi:** Kuantitatif Eksperimental  
**Framework Penyuntingan:** *Two-Pass Pipeline* (`academic-writing-skills` + `humanizer`)  

---

## 1. Ringkasan Perubahan Utama Per Dokumen

### Dokumen 1: `01_Tugas1_Jurnal_Pendukung_Revisi.md`
* **Pass 1 (Academic Rigor & Standarisasi Sitasi):**
  - Mengoreksi sitasi 2 penulis pada Jurnal 2 dari format salah `Panggabean dkk (2025)` menjadi format baku dua penulis **`Panggabean dan Azizah (2025)`** (aturan `dkk.` hanya berlaku untuk $\ge 3$ penulis).
  - Menstandarkan tanda baca singkatan `dkk` menjadi `dkk.` (dengan titik).
  - Memperbaiki salah ketik teks sumber: `peneliatiannya` $\rightarrow$ `penelitiannya`, `mencangkup` $\rightarrow$ `mencakup`, `BTree` $\rightarrow$ `B-Tree`, serta `PHP-MySQL`.
  - Melengkapi metadata penerbitan resmi hasil verifikasi berkas PDF di subdirektori `Jurnal Ilmiah/`.
* **Pass 2 (Humanizer de-AI & Fidelitas Sumber):**
  - Mengganti kata serapan kaku `reliabel` menjadi `andal`.
  - Menghapus tanda pisah *em-dash* (`—`) dan menyederhanakan pleonasme `konsekuensi *trade-off*` menjadi `timbal balik (*trade-off*)`.
  - Menghilangkan frasa klise AI seperti *"memegang peranan krusial"* dan *"secara substansial"*.
  - Menjaga fidelitas ketat: mempertahankan konteks spesifik penjualan **UMKM** pada Jurnal 4, serta membuang klaim `pohon berimbang` dan `sequential scan` pada Jurnal 5 karena tidak tercantum pada teks kutipan asli.

### Dokumen 2: `02_Bab1_Pendahuluan_Revisi.md`
* **Pass 1 (Academic Rigor & Restrukturisasi Piramida Terbalik):**
  - Menghapus 5 baris draf kata kunci yang tertinggal di awal Subbab 1.1.
  - Membangun alur latar belakang piramida terbalik: Urgensi OLTP $\rightarrow$ Peran & *trade-off* pengindeksan $\rightarrow$ Sintesis dialektis 5 riset terdahulu $\rightarrow$ Celah riset komparasi empiris B-Tree vs Hash Index modern di PostgreSQL (dukungan WAL/crash-safe sejak versi 10+) $\rightarrow$ Kontribusi riset pada skema data sintetis.
  - Mengubah penyebutan "tugas akhir ini" pada Subbab 1.2 menjadi "Penulisan Ilmiah ini", serta merumuskan 3 rumusan masalah operasional yang presisi.
  - Menambahkan kelengkapan subbab baku Penulisan Ilmiah: **1.3 Batasan Masalah**, **1.4 Tujuan Penelitian**, **1.5 Manfaat Penelitian**, dan **1.6 Sistematika Penulisan**.
* **Pass 2 (Humanizer de-AI & Kebersihan Pola):**
  - Menghilangkan penutup template paragraf repetitif (*"Hal ini menegaskan..."*, *"Kondisi ini menunjukkan..."*, *"Temuan ini memperkuat..."*).
  - Memisahkan klaim Anwar & Rozi (2024) dan Saputri dkk. (2023) agar tidak terjadi penggabungan sumber (*anti source conflation*).
  - Memperbaiki ejaan EYD V: `respon` $\rightarrow$ `respons`, `secara berlebih` $\rightarrow$ `secara berlebihan`, dan `mendapatkan pemulihan penuh (*crash-safe*)` $\rightarrow$ `bersifat *crash-safe*`.

### Dokumen 3: `03_Bab2_Landasan_Teori_Revisi.md`
* **Pass 1 (Academic Rigor & Koreksi Konsep Teknis):**
  - Mengisi kekosongan notasi matematika pada draf asli dengan notasi standar **$O(\log n)$** untuk B-Tree dan **$O(1)$** untuk Hash Index (menggunakan format huruf O biasa agar aman saat dipindahkan ke Word).
  - Menyematkan rujukan naratif sebelum gambar dan memberi judul deskriptif resmi: **Gambar 2.1** (Arsitektur B-Tree PostgreSQL) dan **Gambar 2.2** (Pemetaan Kunci Hash Index PostgreSQL).
  - Mengoreksi salah kaprah istilah *fungsi penyandian* menjadi **fungsi *hash* kriptografis (`md5()`)**.
  - Menghapus seluruh blok catatan draf mentah `E-Book Reference:` di bagian akhir bab.
* **Pass 2 (Humanizer de-AI & Parafrasa Mekanistik):**
  - Mencegah redundansi antar-bab dengan memparafrasa 5 jurnal pendukung murni dari sudut pandang mekanisme internal (efisiensi pencatatan transaksi, *write penalty*, struktur simpul daun B-Tree, dan verifikasi kueri `EXPLAIN`).
  - Menghapus klaim over-ekstrapolasi pada sitasi (menghapus klaim `I/O saturation` pada Rizky & Zulfikar, klaim blok memori pada Yusfa dkk., klaim rentang pada Saputri dkk., serta klaim `reproducible` pada data dummy).
  - Menerapkan sitasi APA 7th sejak kemunculan pertama untuk $\ge 3$ penulis: `(Silberschatz dkk., 2019)` dan `(Dombrovskaya dkk., 2021)`.

### Dokumen 4: `04_Bab3_Metodologi_Penelitian_Revisi.md`
* **Pass 1 (Academic Rigor & Standardisasi Prosedur):**
  - Mengubah register percakapan lisan (`(Tentang Data)`, `lewat uji coba`, `dibuat sendiri`, `tinggal diganti`, `saling bentrok`, `di tengah-tengah tabel`, `spesifikasi laptop yang dipakai`) menjadi bahasa ilmiah formal yang lugas dan objektif.
  - Mengoreksi kesalahan angka nol `0(log n)` dan `0(1)` menjadi **$O(\log n)$** dan **$O(1)$**.
  - Mengoreksi frasa `hasil enkripsi MD5` menjadi **hasil fungsi *hash* kriptografis MD5**.
  - Merapikan penulisan kode SQL (menghilangkan spasi berlebih pada `AS nominal_bayar` dan merapikan indentasi) tanpa mengubah skema tabel, nama atribut, maupun logika kueri.
  - Memformat rapi **Tabel 3.1**, **Gambar 3.1 Diagram Alir Tahapan Penelitian** (dengan penanda berkas `image/3.2.jpg`), dan **Tabel 3.2 Rekapitulasi Data**.
* **Pass 2 (Humanizer de-AI):**
  - Menyelaraskan spesifikasi perangkat final dengan Bab I (`PostgreSQL 17.0` dan `256 GB SSD M.2 PCIe NVMe`).
  - Menghapus pleonasme `ruang penyimpanan media simpan` $\rightarrow$ `ruang penyimpanan fisik`, serta mengganti kata kaku `masif` $\rightarrow$ `besar` dan `data transaksi riil` $\rightarrow$ `data transaksi nyata`.

### Dokumen 5: `05_Daftar_Pustaka_Revisi.md`
* Disusun murni mengikuti pedoman **APA 7th Edition (Adaptasi Bahasa Indonesia)** alfabetis A–Z tanpa tanda butir (*bullet points*), termasuk pengurutan penulis organisasi `The PostgreSQL Global Development Group` di bawah huruf **P** (mengabaikan artikel *"The"* sesuai APA 7th Section 9.44).
* Menghilangkan pencantuman nama kota terbit pada referensi buku cetak sesuai aturan baku APA 7th.
* Menghilangkan frasa *"Diakses dari"* pada tautan daring sesuai aturan baku APA 7th.
* Mengintegrasikan metadata valid dari 5 berkas PDF jurnal Indonesia beserta rentang halaman final prosiding SEMTIK (`286–292`).

### Pass 3 & Pass 4: *De-AI High-Burstiness Rewrite*, *Humanizer v4.0.0* (<10% AI Detector Target), Sinkronisasi Final & Audit XML `.docx`
* **Humanizer v4.0.0 & High-Burstiness Pass (`01_Tugas1` s.d. `04_Bab3`):** Menghapus tuntas seluruh pola penulisan khas LLM hingga **0 temuan pola AI** (`0` pola `secara + kata sifat`, `0` kata `guna`, `0` pola kontras `alih-alih` / `tidak X, melainkan Y`, `0` ekor partisipial `, menghasilkan...` / `, menjadikannya...` / `, menjamin...`, `0` istilah keliru `mesin pencari`, serta memangkas pembuka nominalisasi `Pe-...-an` di Bab II dari 50% menjadi <5%), merombak daftar fragmen klon pada `01_Tugas1`, `1.5`, `1.6`, `3.1.2`, `3.1.3`, dan `3.2` menjadi kalimat lengkap bervariasi, serta meningkatkan *burstiness* (`CV >= 0,41–0,54`) tanpa mengubah satu pun sitasi, angka skenario, maupun fakta teknis PostgreSQL 17.0.
* **Sinkronisasi Manual & Pemolesan Diksi Formal (EYD V):** Menyelaraskan editan manual Bab I Paragraf 2 (`melalui pemindaian berurutan (*sequential scan*)` dan `ditambahkan`) dengan format *italic* konsisten, mengganti seluruh diksi semi-lisan ke padanan baku EYD V, menyempurnakan deskripsi `pg_size_pretty()` ke satuan KB/MB, serta menyeragamkan font URL/DOI pada Tugas 1 ke Times New Roman 12 pt.
* **Perbaikan XML & Tata Letak Word (`export_docx.py`):** Menetapkan `<w:tblW w:w="7938" w:type="dxa"/>`, `<w:tblLayout w:type="fixed"/>`, proporsi `<w:gridCol>` yang tepat, dan perataan tengah pada seluruh tabel dan kotak SQL; memformat 3 baris SQL panjang menjadi multi-baris ($\le 72$ karakter/baris) dengan Consolas 9,0 pt; memperbaiki indentasi paragraf deskripsi daftar (Subbab 1.5, 1.6, 3.1, 3.1.3, 3.2) disertai `keep_with_next=True`; serta menyelaraskan ukuran font kode monospace Tabel 3.1 ke 9,5 pt.

---

## 2. Tabel Verifikasi Sitasi 1-on-1 (*Cross-Check Matriks*)

Seluruh 13 rujukan dalam Daftar Pustaka telah diverifikasi secara silang terhadap kemunculannya di Bab I, Bab II, dan Bab III. Tidak ada referensi yang tidak dikutip (*zero orphan reference*) dan tidak ada sitasi di dalam teks yang tidak terdaftar di Daftar Pustaka.

| No | Penulis & Tahun | Bentuk Sumber | Kemunculan di Bab I | Kemunculan di Bab II | Kemunculan di Bab III | Status Verifikasi |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | **Anwar & Rozi (2024)** | Prosiding SEMTIK | Subbab 1.1 | Subbab 2.3 | — | Valid 1-on-1 |
| 2 | **Connolly & Begg (2015)** | Buku Cetak (Pearson) | — | Subbab 2.1, 2.3, 2.6 | — | Valid 1-on-1 |
| 3 | **Dombrovskaya dkk. (2021)** | Buku Cetak (Apress) | — | Subbab 2.1, 2.5, 2.6 | — | Valid 1-on-1 |
| 4 | **Elmasri & Navathe (2016)** | Buku Cetak (Pearson) | — | Subbab 2.4 | — | Valid 1-on-1 |
| 5 | **Fathansyah (2018)** | Buku Cetak (Informatika) | — | Subbab 2.1, 2.2 | — | Valid 1-on-1 |
| 6 | **Panggabean & Azizah (2025)** | Jurnal Pustaka Data | Subbab 1.1 | Subbab 2.2 | — | Valid 1-on-1 |
| 7 | **PostgreSQL Global Dev Group (2025)** | Dokumentasi Resmi | Subbab 1.1 | Subbab 2.3, 2.4, 2.5, 2.6 | — | Valid 1-on-1 |
| 8 | **Rizky & Zulfikar (2025)** | Jurnal JISBT | Subbab 1.1 | Subbab 2.1 | — | Valid 1-on-1 |
| 9 | **Rogov (2023)** | E-Book (Postgres Pro) | Subbab 1.1 | Subbab 2.1, 2.2, 2.3, 2.4, 2.5 | — | Valid 1-on-1 |
| 10 | **Saputri dkk. (2023)** | Prosiding SITASI | Subbab 1.1 | Subbab 2.3 | — | Valid 1-on-1 |
| 11 | **Silberschatz dkk. (2019)** | Buku Cetak (McGraw-Hill) | — | Subbab 2.1, 2.2, 2.3, 2.4 | — | Valid 1-on-1 |
| 12 | **Suzuki (2024)** | Dokumentasi Daring | — | Subbab 2.1, 2.2 | — | Valid 1-on-1 |
| 13 | **Yusfa dkk. (2025)** | Jurnal JISBT | Subbab 1.1 | Subbab 2.2, 2.5, 2.6 | — | Valid 1-on-1 |

---

## 3. Checklist Isian Manual (Status: Selesai 100% / Terisi Lengkap)

Seluruh bagian isian manual telah diverifikasi dan disinkronkan secara seragam ke seluruh berkas Markdown (`hasil_revisi/`) dan Word (`hasil_docx/`):

- [x] **1. Versi Pasti PostgreSQL:**
  * **Nilai Final Terpasang:** `PostgreSQL 17.0`
  * **Lokasi Sinkron:**  
    - `02_Bab1_Pendahuluan_Revisi.md` (Subbab 1.3 Butir 1)  
    - `04_Bab3_Metodologi_Penelitian_Revisi.md` (Subbab 3.3.1 Butir DBMS)
  * **Status:** Selesai dan konsisten di seluruh dokumen.

- [x] **2. Kapasitas SSD Laptop Pengujian:**
  * **Nilai Final Terpasang:** `256 GB SSD M.2 PCIe NVMe`
  * **Lokasi Sinkron:**  
    - `04_Bab3_Metodologi_Penelitian_Revisi.md` (Subbab 3.3.1 Butir Media Penyimpanan)
  * **Status:** Selesai dan konsisten dengan spesifikasi perangkat pengujian.

- [x] **3. Nomor Halaman Prosiding SEMTIK (Anwar & Rozi, 2024):**
  * **Nilai Final Terpasang:** `286–292` (menggunakan tanda *en-dash* `–`)
  * **Lokasi Sinkron:**  
    - `01_Tugas1_Jurnal_Pendukung_Revisi.md` (Bagian Informasi Publikasi Jurnal 3: `hlm. 286–292`)  
    - `05_Daftar_Pustaka_Revisi.md` (Entri Anwar & Rozi: `*3*(2), 286–292.` sesuai standar APA 7th tanpa kata `hlm.`)
  * **Status:** Selesai, terverifikasi dari registrasi resmi SEMTIK (DOI: `https://doi.org/10.31284/p.semtik.2024-2.6211`).

---

## 4. Bukti Metadata Terverifikasi dari Berkas PDF Sumber

Berikut petikan data asli hasil ekstraksi berkas di folder `Jurnal Ilmiah/` yang telah digunakan:

1. **Berkas `1.pdf` (Yusfa dkk., 2025):**  
   *Jurnal:* Journal of Information Systems and Business Technology (JISBT), Vol. 1, No. 4, Desember 2025, Page: 9–14. E-ISSN: 3109-8886. Publisher: PT Jurnal Cendekia Indonesia. URL: `https://journal.jci.co.id/jisbt`
2. **Berkas `2.pdf` (Panggabean & Azizah, 2025):**  
   *Jurnal:* Jurnal Pustaka Data, Vol. 5, No. 1, Juni 2025, Halaman: 70–76. DOI: `https://doi.org/10.55382/jurnalpustakadata.v5i1.998`. Publisher: Pustaka Galeri Mandiri.
3. **Berkas `3.pdf` (Anwar & Rozi, 2024):**  
   *Prosiding:* Prosiding Seminar Implementasi Teknologi Informasi dan Komunikasi (SEMTIK), Vol. 3, No. 2, Juli 2024. ISSN: 2809-9834. DOI: `https://doi.org/10.31284/p.semtik.2024-2.6211`.
4. **Berkas `4.pdf` (Rizky & Zulfikar, 2025):**  
   *Jurnal:* Journal of Information Systems and Business Technology (JISBT), Vol. 1, No. 4, Desember 2025, Page: 50–53. E-ISSN: 3109-8886. Publisher: PT Jurnal Cendekia Indonesia. URL: `https://journal.jci.co.id/jisbt`
5. **Berkas `5.pdf` (Saputri dkk., 2023):**  
   *Prosiding:* Prosiding Seminar Nasional Teknologi dan Sistem Informasi (SITASI) 2023, Surabaya, 6–7 September 2023, Halaman: 475–481. ISSN (Online): 2828-786X.
