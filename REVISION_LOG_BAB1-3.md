# REVISION LOG — PENULISAN ILMIAH (BAB I–III)

## 1. Metadata & Konfigurasi Revisi
- **Status Dokumen:** **FINAL — BAB I–III & DAFTAR PUSTAKA SELESAI**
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
| `hasil_revisi/02_Bab1_Pendahuluan_Revisi.md` | Bab I Pendahuluan (1.1–1.6) | **Final (Fase 0–4 + QA Lulus)** |
| `hasil_revisi/03_Bab2_Landasan_Teori_Revisi.md` | Bab II Landasan Teori (2.1–2.6) | **Final (Fase 0–4 + Perbaikan QA)** |
| `hasil_revisi/04_Bab3_Metodologi_Penelitian_Revisi.md` | Bab III Metodologi Penelitian (3.1–3.3.6 + 7 blok SQL) | **Final (Fase 0–4 + Perbaikan QA + Placeholder Ditutup)** |
| `hasil_revisi/05_Daftar_Pustaka_Revisi.md` | Daftar Pustaka (13 entri APA 7th ID) | **Final (Fase 4 + Verifikasi 5 PDF Asli, 0 Placeholder)** |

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
| **Fase 3** | Audit EYD V & Konsistensi Istilah (`editor-eyd-v`) | **SELESAI (Bab I–III Committed)** | Bab I (`cf0d4b6`), Bab II (`f2fe4a9`), dan Bab III (`5fcf217`) committed lokal di `revisi/bab-1-3`. |
| **Fase 4** | Audit Sitasi & Checklist Eksekusi Bab 4 (`audit-sitasi`) | **SELESAI (Committed: `b88d2de`)** | 58 sitasi in-text sinkron 1-ke-1 dengan 13 entri Daftar Pustaka (0 orphan, 0 uncited); urutan sitasi jamak APA 7th Section 8.12 diselaraskan; Checklist Bab IV lengkap. |
| **QA & Ekspor DOCX** | Perbaikan 3 Temuan QA, Penutupan Placeholder, Ekstraksi 3 Gambar & Ekspor `./hasil_docx_revisi/` | **FINAL — BAB I–III & DAFTAR PUSTAKA SELESAI** | Pemeriksaan visual Microsoft Word disetujui; 0 placeholder di `hasil_revisi/`; 3 gambar di `image/`; 5 berkas `.docx` lulus verifikasi XML (0 leak `*`/`$`, 6 persamaan OMML native, 13 entri Hanging Indent 1,27 cm). |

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

### Daftar Placeholder `[PERLU VERIFIKASI PENULIS]` & `[LENGKAPI:]` Aktif
- **0 placeholder aktif** (seluruh 4 placeholder `postgresql.conf` di Bab III Subbab 3.3.1 telah diganti uraian konfigurasi *default* pra-eksekusi Bab IV, dan seluruh 5 tag metadata pada 4 entri Daftar Pustaka telah ditutup sesuai verifikasi 5 PDF asli).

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
  5. Menjaga 100% utuh bit-per-bit seluruh Zona Kebal Bab III: 7 blok kode SQL *inline*, Tabel 3.1, Tabel 3.2, Gambar 3.1 (`image/3.2.jpg`), 6 rumus LaTeX Subbab 3.3.6, spesifikasi perangkat keras/lunak, dan parameter protokol uji.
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
  - *Usulan pesan commit:* `style(bab3): audit EYD V dan penyelarasan glosarium (Fase 3)` *(Committed: `5fcf217`)*

---

## 7. Log Audit Sitasi Fase 4 (`audit-sitasi`) & Checklist Eksekusi Bab IV

### A. Ringkasan Audit Sitasi Bab I–III
- **Gaya Sitasi Terkunci:** APA 7th Edition (Adaptasi Bahasa Indonesia, `dkk.`, `&` dalam kurung vs. `dan` dalam narasi).
- **Total Sitasi dalam Teks:** 58 kemunculan (8 di Bab I, 50 di Bab II, 0 di Bab III) merujuk 13 sumber unik.
- **Total Entri Daftar Pustaka:** 13 entri (urutan alfabetis A–Z valid; `The PostgreSQL Global Development Group` diurutkan di bawah **P** sesuai APA 7th Section 9.44).
- **Status Sinkronisasi 1-ke-1:** **SINKRON PENUH** — `0` *Orphan Citations*, `0` *Uncited References*, `0` kesalahan ejaan nama belakang/tahun/`dkk.`/`&` vs. `dan`.
- **Perbaikan Format & Penanda Metadata di `hasil_revisi/05_Daftar_Pustaka_Revisi.md`:**
  1. **Fathansyah (2018):** `(Edisi Revisi Ketiga)` $\rightarrow$ `(Edisi revisi ke-3)` (*sentence case* keterangan edisi APA 7th).
  2. **Saputri dkk. (2023):** Menambahkan struktur `Dalam *Prosiding...*` + `[LENGKAPI: Penerbit/Penyelenggara]` + `[LENGKAPI: DOI atau URL artikel]`.
  3. **Rizky & Zulfikar (2025)** dan **Yusfa dkk. (2025):** Menambahkan `[LENGKAPI: DOI atau URL langsung artikel]` karena URL saat ini masih mengarah ke beranda jurnal JISBT (`https://journal.jci.co.id/jisbt`).
  4. **The PostgreSQL Global Development Group (2025):** Menambahkan `[PERLU VERIFIKASI PENULIS: pastikan URL mengarah ke dokumentasi versi 17.0 dan verifikasi tahun rilis]` karena URL `/docs/current/` bersifat dinamis.
  5. **Catatan Tata Letak Tipografi (Baris 4):** Merapikan kurung bersarang `(*volume*(isu))` $\rightarrow$ `berformat *volume*(isu)`.
- **Temuan Kemutakhiran (`[CEK KEMUTAKHIRAN]`):**
  - `Connolly & Begg (2015)` (11 tahun) — **Buku teks teori fundamental** (pengecualian wajar).
  - `Elmasri & Navathe (2016)` (10 tahun) — **Buku teks teori fundamental** (pengecualian wajar).
  - `Fathansyah (2018)` (8 tahun) & `Silberschatz dkk. (2019)` (7 tahun) — **Buku teks teori fundamental** (> 5 tahun, pengecualian wajar).
  - Seluruh 5 artikel jurnal/prosiding empiris (2023–2025) serta 4 rujukan teknis PostgreSQL (2021–2025) berada dalam rentang **1–5 tahun (Mutakhir)**.
- **Penyelarasan Urutan Sitasi Jamak dalam Kurung (APA 7th Section 8.12 — SELESAI):**
  - Menukar `(Rogov, 2023; The PostgreSQL Global Development Group, 2025)` $\rightarrow$ `(The PostgreSQL Global Development Group, 2025; Rogov, 2023)` pada `hasil_revisi/02_Bab1_Pendahuluan_Revisi.md` (L13) dan `hasil_revisi/03_Bab2_Landasan_Teori_Revisi.md` (L9).
  - Seluruh sitasi jamak lain di Bab I–II (`(Dombrovskaya dkk., 2021; Rogov, 2023)` di Bab II L16 & L61, serta `(Rogov, 2023; Suzuki, 2024)` di Bab II L61) telah dipindai dan terverifikasi 100% mengikuti urutan alfabetis Daftar Pustaka (D < P < R < S).
- **Pesan Commit Fase 4:** `docs(pustaka): audit sitasi APA 7th, selaraskan urutan sitasi jamak, dan lengkapi checklist Bab IV (Fase 4)`

---

### B. Checklist Eksekusi Bab IV (Pra-Eksekusi s.d. Pasca-Revisi)

#### 1. Pra-Eksekusi & Verifikasi Konfigurasi PostgreSQL 17.0 (Untuk Pencatatan Nilai Aktual di Bab IV)
- [ ] Tutup seluruh aplikasi berat dan `pgAdmin 4` di latar belakang agar RAM 8 GB bersih; jalankan seluruh eksperimen secara eksklusif melalui **`psql` CLI**.
- [ ] Verifikasi versi DBMS (`SELECT version();`) sesuai `PostgreSQL 17.0` pada `Windows 11 Home 64-bit`.
- [ ] Jalankan 4 kueri berikut di `psql` lalu catat nilai bawaan (*default*) aktualnya pada Bab IV (Subbab Implementasi Lingkungan Uji):
  - [ ] `SHOW shared_buffers;`
  - [ ] `SHOW work_mem;`
  - [ ] `SHOW effective_cache_size;`
  - [ ] `SHOW max_parallel_workers_per_gather;` (nilai bawaan server)

#### 2. Urutan Eksekusi Eksperimen Terkontrol di `psql` (Total 225 Pengukuran + 9 Data Ukuran)
- [ ] Buat `db_riset_indeks` dan tabel `transaksi_pembayaran` tanpa `UNIQUE` pada `kode_referensi` (Subbab 3.3.2); pastikan lewat `\d transaksi_pembayaran` bahwa hanya `transaksi_pembayaran_pkey` yang ada.
- [ ] Aktifkan pencatatan log sesi `psql` (`\o log_bab4_<volume>_<skenario>.txt`) agar seluruh keluaran `EXPLAIN (ANALYZE, BUFFERS)` terekam mentah dan dapat diaudit.
- [ ] Jalankan siklus penuh secara berurutan untuk **Volume 100.000**, **500.000**, dan **1.000.000 baris**:
  - [ ] Jalankan blok 3.3.3 (`DROP INDEX IF EXISTS` keduanya $\rightarrow$ `TRUNCATE TABLE transaksi_pembayaran RESTART IDENTITY;` $\rightarrow$ `SELECT setseed(0.5);` $\rightarrow$ `INSERT ... generate_series(1, N)` $\rightarrow$ `VACUUM ANALYZE transaksi_pembayaran;`).
  - [ ] Catat ukuran tabel utama `pg_relation_size('transaksi_pembayaran')` (`ukuran_terformat` & `ukuran_bytes`).
  - [ ] Tetapkan sesi tunggal `SET max_parallel_workers_per_gather = 0;` dan pastikan `SHOW max_parallel_workers_per_gather;` bernilai `0`.
  - [ ] **Skenario A (Tanpa Indeks):** Jalankan `DROP INDEX IF EXISTS` (keduanya) + `ANALYZE transaksi_pembayaran;`. Uji 5 kunci sampel tersebar (1%, 25%, 50%, 75%, 99% dari $N$): **2x *warm-up* (buang)** + **5x eksekusi terukur** per kunci ($m = 25$).
  - [ ] **Skenario B (Indeks B-Tree):** Jalankan `CREATE INDEX idx_btree_kode_ref ... USING btree` + `ANALYZE`. Catat ukuran `idx_btree_kode_ref` via `pg_relation_size()`. Ulangi protokol 5 kunci $\times$ (2 *warm-up* + 5 ukur) = 25 data ukur.
  - [ ] **Skenario C (Indeks *Hash*):** Jalankan `DROP INDEX idx_btree_kode_ref` + `CREATE INDEX idx_hash_kode_ref ... USING hash` + `ANALYZE`. Catat ukuran `idx_hash_kode_ref` via `pg_relation_size()`. Ulangi protokol 5 kunci $\times$ (2 *warm-up* + 5 ukur) = 25 data ukur.

#### 3. Bukti Pengujian & Perhitungan Wajib untuk Tabel 3.2 dan Subbab 3.3.6 (Bab IV)
- [ ] Verifikasi **`Scan Node`** pada setiap log: Skenario A wajib `Seq Scan` (bukan `Parallel Seq Scan`), Skenario B wajib `Index Scan using idx_btree_kode_ref`, Skenario C wajib `Index Scan using idx_hash_kode_ref`.
- [ ] Verifikasi ***constant folding* `md5()`**: pastikan baris `Index Cond` / `Filter` menampilkan konstanta literal `'TRX-...'` (bukan evaluasi fungsi per baris).
- [ ] Catat seluruh metrik mentah & agregat Tabel 3.2 untuk 9 kombinasi perlakuan: `Jalur Akses (Scan Node)`, rata-rata *Planning Time* (ms), rata-rata $\bar{x}$ dan standar deviasi $s$ *Execution Time* (ms), *Shared Buffers Hit* (blok), *Shared Buffers Read* (blok — perhatikan perilaku *ring buffer* 256 KB pada *Seq Scan* 500k & 1M baris), dan *Ukuran Indeks* (MB & *byte*).
- [ ] Hitung seluruh metrik analisis Subbab 3.3.6: $\bar{x}$, $s$, Persentase Penurunan Waktu (%), Faktor Percepatan (*Speedup*), Penghematan Ruang (%), dan Rasio Ukuran Indeks terhadap Tabel Utama (%).
- [ ] Ambil tangkapan layar (*screenshot*) representatif keluaran `psql` untuk setiap skenario sebagai bukti visual Bab IV / Lampiran.

#### 4. Langkah Pasca-Revisi & Sinkronisasi Dokumen Akhir (Status: FINAL — Disetujui Secara Visual di Word)
- [x] Lengkapi dan tutup 4 penanda metadata di `hasil_revisi/05_Daftar_Pustaka_Revisi.md` sesuai verifikasi 5 PDF asli (PostgreSQL URL `/docs/17/`, JISBT URL resmi, SITASI 2023 tanpa DOI/URL/penerbit terpisah).
- [x] Ekstrak 3 gambar tertanam (`word/media/image1.jpg`–`image3.jpg`) dari `hasil_docx/Naskah_PI_Bab1_sd_DaftarPustaka_Naufal_Ali_Hilmi.docx` ke direktori `image/` (`image/2.3.jpg`, `image/2.4.jpg`, `image/3.2.jpg`) dengan verifikasi SHA-256 100% cocok.
- [x] Ekspor ulang seluruh berkas Markdown final (`02_Bab1` s.d. `05_Daftar_Pustaka`) ke 5 berkas `.docx` baru di `./hasil_docx_revisi/` menggunakan `export_docx_revisi.py` (A4, margin 4-4-3-3 cm, Times New Roman 12 pt spasi 1,5, 3 gambar tertanam, 6 persamaan OMML native, Tabel 3.2 8 kolom `7938 dxa` 9 pt, 7 kotak SQL Consolas 8,5 pt, Hanging Indent 1,27 cm untuk 13 entri Daftar Pustaka) tanpa menyentuh arsip lama di `hasil_docx/`.

---

## 8. Log Finalisasi Pasca-QA & Ekspor DOCX (**FINAL — BAB I–III & DAFTAR PUSTAKA SELESAI**)
- **Perbaikan 3 Temuan Mikro QA & Mitigasi Ekspor:**
  1. `hasil_revisi/03_Bab2_Landasan_Teori_Revisi.md` (L56–57): `***Planning Time*:**` / `***Execution Time*:**` $\rightarrow$ `***Planning Time***:` / `***Execution Time***:`.
  2. `hasil_revisi/04_Bab3_Metodologi_Penelitian_Revisi.md` (L38, L67, L247–266): `(Tanpa Indeks ...)` $\rightarrow$ `(tanpa indeks ...)`; `persentase penurunan waktu (*speedup*)` $\rightarrow$ `persentase penurunan waktu dan faktor percepatan (*speedup*)`; penyisipan baris kosong pemisah pada 3 pasang blok display math `$$...$$`.
  3. `REVISION_LOG_BAB1-3.md` (L113): koreksi `5 blok kode SQL *inline*` $\rightarrow$ `7 blok kode SQL *inline*`.
- **Penutupan Placeholder (0 Tersisa di `hasil_revisi/`):**
  - Bab III Subbab 3.3.1: 4 placeholder `postgresql.conf` diganti uraian konfigurasi *default* PostgreSQL 17.0 (nilai aktual diverifikasi via `SHOW` di Bab IV) + kunci sesi `SET max_parallel_workers_per_gather = 0;`.
  - Daftar Pustaka: 5 tag placeholder pada 4 entri ditutup sesuai verifikasi 5 PDF asli (`https://www.postgresql.org/docs/17/`, `https://journal.jci.co.id/jisbt`, dan format bersih SITASI 2023).
- **Artifak Ekspor Baru (Arsip `hasil_docx/` 100% Utuh):**
  - Gambar terverifikasi SHA-256: `image/2.3.jpg`, `image/2.4.jpg`, `image/3.2.jpg`.
  - Skrip ekspor reproduksibel: `export_docx_revisi.py`.
  - Hasil ekspor `./hasil_docx_revisi/`: `02_Bab1_Pendahuluan.docx`, `03_Bab2_Landasan_Teori.docx`, `04_Bab3_Metodologi_Penelitian.docx`, `05_Daftar_Pustaka.docx`, dan `Naskah_PI_Bab1_sd_DaftarPustaka_Naufal_Ali_Hilmi_Revisi.docx`.
  - *Pesan commit lokal penutup:* `docs(bab1-3): finalisasi pasca-QA, tutup placeholder, ekstrak gambar, dan ekspor DOCX Bab I-III`
