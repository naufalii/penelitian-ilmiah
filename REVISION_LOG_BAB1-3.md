# REVISION LOG — PENULISAN ILMIAH (BAB I–III)

## 1. Metadata & Konfigurasi Revisi
- **Judul PI:** Analisis Komparasi Kinerja Indeks B-Tree dan Hash Index terhadap Waktu Eksekusi Kueri pada Tabel Transaksional PostgreSQL dengan Skema Data Sintetis *(judul resmi dipertahankan)*
- **Peneliti:** Naufal Ali Hilmi
- **Branch Kerja Git:** `revisi/bab-1-3` (dibuat dari `main` commit `38c4d24`; tanpa `git push` / `git reset --hard`)
- **Cakupan Revisi (Scope Lock):** Bab I–Bab III dan Daftar Pustaka (Pra-Eksekusi; Bab IV dan Bab V belum dibuat)
- **Gaya Sitasi Terkunci:** **APA 7th Edition (Adaptasi Bahasa Indonesia dengan `dkk.`)**
- **Skill Aktif (Jalur Global — 9 skill internasional di `.claude/skills/` & `.agents/skills/` diabaikan):**
  1. `C:\Users\user\.gemini\config\skills\simulasi-dosen-penguji\SKILL.md`
  2. `C:\Users\user\.gemini\config\skills\humanizer-skripsi-id\SKILL.md`
  3. `C:\Users\user\.gemini\config\skills\editor-eyd-v\SKILL.md`
  4. `C:\Users\user\.gemini\config\skills\audit-sitasi\SKILL.md`

---

## 2. Peta File Repositori

### Target Penyuntingan Aktif (Branch `revisi/bab-1-3`)
| File | Cakupan | Status |
| :--- | :--- | :--- |
| `hasil_revisi/02_Bab1_Pendahuluan_Revisi.md` | Bab I Pendahuluan (1.1–1.6) | **Fase 3 Selesai (Committed: `cf0d4b6`)** |
| `hasil_revisi/03_Bab2_Landasan_Teori_Revisi.md` | Bab II Landasan Teori (2.1–2.6) | **Fase 3 Selesai (Committed: `f2fe4a9`)** |
| `hasil_revisi/04_Bab3_Metodologi_Penelitian_Revisi.md` | Bab III Metodologi Penelitian (3.1–3.3.6 + 7 blok SQL) | **Fase 3 Selesai** (Menunggu Konfirmasi Sebelum Fase 4) |
| `hasil_revisi/05_Daftar_Pustaka_Revisi.md` | Daftar Pustaka (13 entri APA 7th ID) | Belum Diubah (Menunggu Fase 4) |

### Berkas *Read-Only* (Dilarang Diubah)
- `hasil_revisi/01_Tugas1_Jurnal_Pendukung_Revisi.md` (referensi silang sitasi)
- `hasil_revisi/00_AUDIT_DAN_CHANGELOG.md` (catatan riwayat audit lama & metadata PDF jurnal)
- Seluruh berkas Word di `hasil_docx/*.docx` (`01_Tugas1` s.d. `05_Daftar_Pustaka` dan `Naskah_PI_Bab1_sd_DaftarPustaka_Naufal_Ali_Hilmi.docx`)

---

## 3. Global Terminology Lock (TERKUNCI — Gate Fase 0)

| No | Konsep / Istilah | Bentuk Terkunci | Aturan Format EYD V |
| :---: | :--- | :--- | :--- |
| 1 | Basis data | **basis data** | Tegak (baku KBBI); `database` hanya dipertahankan pada kutipan langsung / judul rujukan. |
| 2 | Kueri | **kueri** | Tegak (baku KBBI). |
| 3 | Penamaan Indeks B-Tree | **indeks B-Tree** (atau **B-Tree** saat merujuk strukturnya) | Tegak; judul resmi PI dipertahankan apa adanya. |
| 4 | Penamaan Indeks Hash | **indeks *hash*** | `indeks` tegak, `*hash*` miring (Opsi B terkunci); kode SQL `USING hash` tetap di *inline code*. |
| 5 | Pemindaian tanpa indeks | **pemindaian berurutan (*sequential scan*)** saat definisi; ***Sequential Scan*** saat merujuk *scan node* PostgreSQL | Hapus variasi `pemindaian sekuensial`; miring untuk istilah Inggris. |
| 6 | Data buatan | **data sintetis** (padanan `(*synthetic data*)` cukup sekali di Bab I) | Tegak (baku KBBI); seragamkan variasi `data buatan` / `baris buatan` / `data tiruan`. |
| 7 | Server | **server** | Tegak (baku KBBI). |
| 8 | Media penyimpanan / disk | ***disk*** (miring) atau **media penyimpanan** / **ruang penyimpanan fisik** (tegak) | Hapus frasa `piringan disk` karena perangkat uji memakai SSD M.2 PCIe NVMe. |
| 9 | Satuan ukuran & waktu | ***byte*** (miring konsisten), **KB**, **MB**, **GB**, **ms** | Hapus variasi `Bytes` pada Tabel 3.2; beri 1 spasi antara angka dan satuan (`8 KB`, `4 *byte*`, `256 GB`, `15 ms`), kecuali `%` (`100%`). |
| 10 | Metrik & istilah teknis asing | Dicetak **miring konsisten** (termasuk di header tabel & sub-butir): `*Planning Time*`, `*Execution Time*`, `*Shared Buffers*`, `*Shared Buffers Hit*`, `*Shared Buffers Read*`, `*Index Size*`, `*Command Line Interface*`, `*shared hit*`, `*shared read*`, `*warm cache*`, `*cold cache*`, `*crash-safe*`, `*heap file*`, `*heap table*`, `*pages*`, `*hash*`, `*bucket*`, `*hash collision*`, `*overflow pages*`, `*insert*`, `*update*`, `*delete*`, `*e-commerce*`, `*Scan Node*`, `*warm-up*`, `*ring buffer*`, `*visibility map*`, `*hint bits*`, `*single-worker*`, `*constant folding*` | Miring penuh untuk istilah asing non-KBBI; sintaks/fungsi/kolom SQL tetap dalam *inline code*. |
| 11 | Rujukan Bab, Tabel, Gambar | **Bab I–Bab V**, **Tabel X.Y**, **Gambar X.Y** | Kapital jika diikuti nomor; huruf kecil jika umum (*pada tabel berikut*). |
| 12 | Kata penghubung *di mana* | **Dihapus** dari fungsi konjungsi | Ganti dengan `yang`, `ketika`, `tempat`, atau struktur kalimat aktif/pasif baku. |

---

## 4. Status Progres Pipeline

| Fase | Deskripsi | Status | Catatan |
| :---: | :--- | :---: | :--- |
| **Fase 0** | Repo Auto-Discovery, Git Check & Glosarium | **SELESAI** | Branch `revisi/bab-1-3` aktif; Glosarium & APA 7th ID terkunci. |
| **Fase 1** | Audit Kelayakan Rancangan (`simulasi-dosen-penguji`) + Revisi Substansi Bab I–III | **SELESAI (Committed: `e900222`)** | Seluruh temuan K-1..K-3, M-1..M-4, dan m-1..m-3 diterapkan dan di-commit lokal di `revisi/bab-1-3`. |
| **Fase 2** | Naturalisasi & Penghapusan Pola AI (`humanizer-skripsi-id`) | **SELESAI (Bab I–III Committed)** | Bab I (`08e4f92`), Bab II (`080f0d1`), dan Bab III (`9f1a6e4`) committed lokal di `revisi/bab-1-3`. |
| **Fase 3** | Audit EYD V & Konsistensi Istilah (`editor-eyd-v`) | **SELESAI (Bab I–III; Bab III Menunggu Commit)** | Bab I (`cf0d4b6`) & Bab II (`f2fe4a9`) committed; Bab III selesai, menunggu konfirmasi sebelum Fase 4. |
| **Fase 4** | Audit Sitasi & Checklist Eksekusi Bab 4 (`audit-sitasi`) | **BELUM DIMULAI** | Meliputi audit 13 referensi + Checklist Eksekusi Bab 4. |

---

## 5. Log Audit & Revisi Substansi Fase 1 (`simulasi-dosen-penguji`)

### Status Implementasi Temuan Gate Fase 1
| Kode | Tingkat | Ringkasan Temuan | Status | Lokasi Penerapan |
| :---: | :---: | :--- | :---: | :--- |
| **K-1** | `[KRITIS]` | Celah *ring buffer* & ketiadaan `Shared Buffers Read` + `Jalur Akses (Scan Node)` pada Tabel 3.2 | **SELESAI** | Bab II (2.5), Bab III (3.3.5, Tabel 3.2) |
| **K-2** | `[KRITIS]` | Revisi Opsi 2A: 5 kunci sampel tersebar (1%, 25%, 50%, 75%, 99%), 2x *warm-up* dibuang + 5x terukur ($\bar{x}$ & $s$), hapus klaim keliru bias *heap*, kunci *warm cache* di Batasan 1.3 | **SELESAI** | Bab I (1.3), Bab III (3.2, 3.3.5, 3.3.6, Tabel 3.2) |
| **K-3** | `[KRITIS]` | Parameter PostgreSQL 17.0 (`[PERLU VERIFIKASI PENULIS: ...]`) & `SET max_parallel_workers_per_gather = 0;` (*single-worker*) | **SELESAI** | Bab I (1.3), Bab III (3.1.3, 3.2, 3.3.1, 3.3.5) |
| **M-1** | `[MAYOR]` | Penyelarasan Variabel Terikat Utama vs Metrik Pendukung Diagnostik | **SELESAI** | Bab I (1.3, 1.6), Bab III (3.1.3, 3.2, 3.3.5, Tabel 3.2) |
| **M-2** | `[MAYOR]` | Tambahan batasan eksplisit (*write penalty*, `CREATE INDEX`, *cold cache*, *crash recovery* WAL, kueri rentang) & teori ringkas `VACUUM ANALYZE`, indeks implisit `PK`/`UNIQUE`, *warm/cold cache*, *ring buffer*, dan `pg_relation_size()` vs `pg_indexes_size()` (hanya memakai referensi existing) | **SELESAI** | Bab I (1.3, 1.6), Bab II (2.1, 2.2, 2.5) |
| **M-3** | `[MAYOR]` | Update SQL 3.3.3 (`DROP INDEX IF EXISTS` + `SELECT setseed(0.5);`), `ANALYZE` di Skenario A (3.3.4), ukuran tabel utama `pg_relation_size('transaksi_pembayaran')` (3.3.5), dan keterangan indeks PK `transaksi_pembayaran_pkey` (3.3.2) | **SELESAI** | Bab III (3.3.2, 3.3.3, 3.3.4, 3.3.5) |
| **M-4** | `[MAYOR]` | Penambahan Subbab 3.3.6 Teknik Analisis Data (rumus $\bar{x}$, $s$, penurunan waktu %, *speedup*, penghematan ruang %, rasio ukuran indeks terhadap tabel utama) | **SELESAI** | Bab III (3.2, 3.3.6) |
| **m-1** | `[MINOR]` | Penetapan `psql` CLI sebagai klien pengujian eksklusif | **SELESAI** | Bab I (1.3), Bab III (3.1.3, 3.2, 3.3.1, 3.3.5) |
| **m-2** | `[MINOR]` | Keterangan *constant folding* `md5()` & perubahan alias `AS ukuran_mb` $\rightarrow$ `AS ukuran_terformat` | **SELESAI** | Bab III (3.3.5) |
| **m-3** | `[MINOR]` | Penegasan dimensi kinerja indeks di Bab 1.1, penghapusan `piringan disk` (Bab 2.1), dan pembeda *Index Scan* vs *Bitmap Index Scan* (Bab 2.2) | **SELESAI** | Bab I (1.1), Bab II (2.1, 2.2) |
| **m-4** | `[MINOR]` | Arsip gambar mentah (`image/2.3.jpg`, `image/2.4.jpg`, `image/3.2.jpg`) belum tersimpan terpisah di repo | **DICATAT** | Tertanam di `hasil_docx/*.docx` |

### Daftar Placeholder `[PERLU VERIFIKASI PENULIS]` Aktif
- `hasil_revisi/04_Bab3_Metodologi_Penelitian_Revisi.md` (Subbab 3.3.1):
  - `shared_buffers`: `[PERLU VERIFIKASI PENULIS: hasil SHOW shared_buffers]`
  - `work_mem`: `[PERLU VERIFIKASI PENULIS: hasil SHOW work_mem]`
  - `effective_cache_size`: `[PERLU VERIFIKASI PENULIS: hasil SHOW effective_cache_size]`
  - `max_parallel_workers_per_gather` (bawaan server): `[PERLU VERIFIKASI PENULIS: hasil SHOW max_parallel_workers_per_gather]`

---

## 6. Log Penyuntingan Fase 2 & Fase 3

### Fase 2 — Naturalisasi & Penghapusan Pola AI (`humanizer-skripsi-id`)
- **Bab I (`hasil_revisi/02_Bab1_Pendahuluan_Revisi.md`) — SELESAI:**
  1. Menghapus penghubung *English-ism* `di mana` pada Subbab 1.1 paragraf 3 (klaim Rizky & Zulfikar, 2025) serta menghilangkan pola katalogisasi mekanis (*"Temuan serupa dilaporkan..."*, *"Untuk struktur indeks spesifik..."*).
  2. Menghapus transisi mekanis `Selain itu,` (Subbab 1.1 paragraf 5) dan menggantinya dengan tautan ide organik (*"Dari sisi penyimpanan,"*).
  3. Menghapus pleonasme dan tautologi (*"bersifat crash-safe dan tahan terhadap kegagalan mendadak"*, *"Penelitian dalam Penulisan Ilmiah ini"*, *"panjang karakter tetap 36 karakter"*, *"diperbarui ... diperbarui"*, *"pengujian ... pengujian"*).
  4. Menajamkan pembuka latar belakang dan menyederhanakan konstruksi nominalisasi berlebih (*"Pembuatan indeks ... lazim digunakan"* $\rightarrow$ *"Untuk menekan latensi pembacaan, basis data lazim dilengkapi struktur indeks"*).
  5. Memecah kalimat panjang beruntun pada Subbab 1.6 (Bab II & Bab III) agar ritme kalimat lebih bervariasi tanpa mengurangi satu pun substansi Fase 1, angka, rumus, sitasi, maupun istilah Glosarium Terkunci.
  - *Usulan pesan commit:* `style(bab1): naturalisasi gaya bahasa akademik dan hapus pola AI (Fase 2)`
- **Bab II (`hasil_revisi/03_Bab2_Landasan_Teori_Revisi.md`) — SELESAI:**
  1. Menghapus penghubung *English-ism* `di mana` pada Subbab 2.2 paragraf 1 (analogi Fathansyah, 2018) serta seluruh tanda pisah panjang (`—`) pada Subbab 2.5 paragraf 5 (`pg_relation_size()` vs. `pg_indexes_size()`).
  2. Menghapus rantai transisi mekanis dan kalimat maraton (`Adapun...`, `agar... agar...` pada Subbab 2.1; rantai `sebaliknya... Meskipun demikian... Oleh sebab itu...` pada Subbab 2.5) menjadi kalimat-kalimat terukur dengan ritme bervariasi.
  3. Menghilangkan seluruh bentuk kasual (`tiap` $\rightarrow$ `setiap`, `bisa` $\rightarrow$ `dapat`, `menaruh` $\rightarrow$ `menyimpan`, `ongkos baca` $\rightarrow$ `biaya pembacaan`, `segelintir` $\rightarrow$ `sedikit variasi`) sambil menjaga register formal-akademik.
  4. Mengurangi konstruksi klise pembuka/definisi dan deret tiga contoh berulang (*Rule of Three*) pada Subbab 2.4 tanpa mengurangi ketajaman penjelasan teknis.
  5. Menjaga utuh seluruh materi tambahan Fase 1 (`VACUUM ANALYZE`, `pg_statistic`, *visibility map*, *hint bits*, indeks implisit `PRIMARY KEY`/`UNIQUE`, *warm/cold cache*, *ring buffer* 256 KB, `pg_relation_size()` vs. `pg_indexes_size()`), kejelasan WAL *crash-safe*, seluruh sitasi, notasi kompleksitas, rujukan Gambar 2.1–2.2, serta istilah Glosarium Terkunci.
  - *Usulan pesan commit:* `style(bab2): naturalisasi gaya bahasa akademik dan hapus pola AI (Fase 2)`
- **Bab III (`hasil_revisi/04_Bab3_Metodologi_Penelitian_Revisi.md`) — SELESAI:**
  1. Menghapus seluruh tanda pisah panjang (`—`) pada Subbab 3.3.1 (keterangan `psql`) dan Subbab 3.3.5 (keterangan distribusi *bucket* dan *hash collision*) serta menggantinya dengan koma dan tanda kurung baku.
  2. Mengganti seluruh bentuk kasual (`tiap` $\rightarrow$ `setiap` di Subbab 3.2 & 3.3.3–3.3.5; `bisa` $\rightarrow$ `dapat` di Subbab 3.3.2; `lebih dulu` $\rightarrow$ `terlebih dahulu` di Subbab 3.3.4; `memegang` $\rightarrow$ `memiliki` di Subbab 3.3.3).
  3. Menghapus pembuka/transisi kaku (`Adapun...`, `adalah sebagai berikut:`) dan tautologi/pleonasme prosedural (`Tahap awal dimulai dari pengkajian...`, `satu perangkat komputer yang sama`, `dibangkitkan sendiri... milik instansi atau perusahaan luar`).
  4. Memecah kalimat maraton pada Variabel Kontrol (Subbab 3.1.3), paragraf penjelasan `kode_referensi` (Subbab 3.1.1), dan penjelasan *constant folding* `md5()` (Subbab 3.3.5) untuk variasi ritme yang lugas.
  5. Menjaga 100% utuh bit-per-bit seluruh Zona Kebal Bab III: 5 blok kode SQL *inline*, Tabel 3.1, Tabel 3.2, Gambar 3.1 (`image/3.2.jpg`), 6 rumus LaTeX Subbab 3.3.6, spesifikasi perangkat keras/lunak, parameter protokol uji, dan 4 placeholder `[PERLU VERIFIKASI PENULIS: ...]`.
  - *Usulan pesan commit:* `style(bab3): naturalisasi gaya bahasa akademik dan hapus pola AI (Fase 2)` *(Committed: `9f1a6e4`)*

### Fase 3 — Audit EYD V & Konsistensi Istilah (`editor-eyd-v`)
- **Bab I (`hasil_revisi/02_Bab1_Pendahuluan_Revisi.md`) — SELESAI (8 koreksi EYD V & Glosarium):**
  1. Menghapus koma sebelum konjungsi subordinatif akibat `sehingga` pada 4 lokasi Subbab 1.1 (baris 7, 11, dan 13).
  2. Menyeragamkan konjungsi `Meski` $\rightarrow$ `Meskipun` (Subbab 1.1 baris 7) dan bentuk kasual `tiap` $\rightarrow$ `setiap` (Subbab 1.1 baris 13).
  3. Menyeragamkan `ruang simpan` $\rightarrow$ `ruang penyimpanan` dan `berkat B-Tree` $\rightarrow$ `berkat indeks B-Tree` (Subbab 1.1 baris 9) sesuai Global Terminology Lock.
  4. Mengoreksi kapitalisasi, huruf miring satuan asing, serta menghindari kurung bersarang: `Megabyte atau *byte*` $\rightarrow$ `*megabyte* [MB] atau *byte*` (Subbab 1.3 butir 7).
  5. Mengurai penulisan miring bergaris miring `*warm/cold cache* dan *ring buffer*` $\rightarrow$ `*warm cache*, *cold cache*, dan *ring buffer*` (Subbab 1.6 baris 63).
  - *Usulan pesan commit:* `style(bab1): audit EYD V dan penyelarasan glosarium (Fase 3)` *(Committed: `cf0d4b6`)*
- **Bab II (`hasil_revisi/03_Bab2_Landasan_Teori_Revisi.md`) — SELESAI (9 koreksi EYD V & Glosarium):**
  1. Mengoreksi kapitalisasi & huruf miring satuan asing di tengah kalimat: `8 Kilobyte (KB)` $\rightarrow$ `8 *kilobyte* (KB)` (Subbab 2.1 baris 7) dan `Kilobyte (KB) atau Megabyte (MB)` $\rightarrow$ `*kilobyte* (KB) atau *megabyte* (MB)` (Subbab 2.5 baris 63).
  2. Menghapus tanda koma sebelum konjungsi subordinatif akibat `sehingga` pada 6 lokasi lintas Bab II (Subbab 2.1 baris 9, Subbab 2.3 baris 34, Subbab 2.4 baris 46 & 48 [2x], dan Subbab 2.5 baris 61).
  3. Mengubah diksi `lebih dulu` $\rightarrow$ `terlebih dahulu` (Subbab 2.1 baris 9) dan menyeragamkan `ruang simpan` $\rightarrow$ `ruang penyimpanan` (Subbab 2.3 baris 34) sesuai Global Terminology Lock.
  - *Usulan pesan commit:* `style(bab2): audit EYD V dan penyelarasan glosarium (Fase 3)` *(Committed: `f2fe4a9`)*
- **Bab III (`hasil_revisi/04_Bab3_Metodologi_Penelitian_Revisi.md`) — SELESAI (7 koreksi EYD V & Glosarium):**
  1. Menghapus tanda koma sebelum konjungsi subordinatif akibat `sehingga` pada 3 lokasi (Subbab 3.1 baris 9, Subbab 3.3.3 baris 109, dan Subbab 3.3.5 baris 200).
  2. Mengoreksi kapitalisasi & huruf miring satuan asing di tengah kalimat: `satuan Megabyte (MB) atau *byte*` $\rightarrow$ `satuan *megabyte* (MB) atau *byte*` (Subbab 3.1.3 baris 40).
  3. Menyeragamkan `rasio ruang simpan indeks` $\rightarrow$ `rasio ruang penyimpanan indeks` (Subbab 3.3.5 baris 226) sesuai Global Terminology Lock #8.
  4. Menggabungkan bentuk terikat `pasca-` dengan istilah asing miring memakai tanda hubung: `pasca *warm-up*` $\rightarrow$ `pasca-*warm-up*` (Subbab 3.3.6 baris 246).
  5. Menambahkan tanda titik pada singkatan umum `vs` $\rightarrow$ `vs.` (Subbab 3.3.6 baris 263).
  - *Usulan pesan commit:* `style(bab3): audit EYD V dan penyelarasan glosarium (Fase 3)`

---

## 7. Log Audit Sitasi Fase 4 & Checklist Eksekusi Bab IV
*(Akan diisi pada Fase 4).*
