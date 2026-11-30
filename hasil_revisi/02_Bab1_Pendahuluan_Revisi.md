# BAB I
# PENDAHULUAN

## 1.1 Latar Belakang
Sistem basis data relasional pada layanan transaksi digital memproses beban kerja *Online Transaction Processing* (OLTP) yang menuntut waktu tanggap rendah. Pada tahap awal operasional, pencarian baris umumnya selesai dalam hitungan milidetik. Ketika rekaman transaksi bertambah hingga ratusan ribu atau jutaan baris, waktu eksekusi kueri baca meningkat tajam; koneksi klien tertahan lebih lama dan permintaan mulai menumpuk di sisi server.

Untuk menekan latensi pembacaan, basis data lazim dilengkapi struktur indeks. Cara kerjanya menyerupai katalog rujukan sehingga mesin basis data menemukan baris sasaran tanpa membaca seluruh blok tabel melalui pemindaian berurutan (*sequential scan*). Meskipun mempercepat pencarian, pemasangan indeks tetap membawa konsekuensi pada beban tulis. Panggabean dan Azizah (2025) menunjukkan bahwa indeks pada kolom utama mempercepat kueri sekaligus menghemat pemakaian CPU dan memori, tetapi memperlambat operasi *insert* maupun *update*. Biaya tambahan ini muncul karena struktur indeks harus ikut diperbarui setiap kali baris baru dimasukkan atau nilainya diubah.

Dampak penerapan indeks pada beban kerja transaksional tercatat dalam beberapa studi empiris. Yusfa dkk. (2025) mendapati sistem presensi daring kampus berjalan lambat ketika tabel belum memiliki indeks, lalu penambahan indeks pada kolom kunci yang dievaluasi melalui `EXPLAIN` langsung menurunkan waktu pemrosesan kueri. Pada aplikasi *e-commerce* UMKM, Rizky dan Zulfikar (2025) melaporkan bahwa pengindeksan kolom pencarian disertai normalisasi tabel mempercepat penelusuran produk dan pencatatan transaksi. Sementara itu, pada struktur indeks tertentu, Anwar dan Rozi (2024) mencatat bahwa indeks B-Tree di MySQL menekan total waktu kueri Grafana dengan pemakaian ruang penyimpanan yang tetap terjaga, dan Saputri dkk. (2023) menunjukkan penurunan durasi pencarian serta pengurutan data berkat indeks B-Tree.

Pada sebagian besar DBMS relasional, B-Tree menjadi metode indeks bawaan. Struktur pohon berimbang ini bekerja dengan kompleksitas waktu pencarian logaritmik $O(\log n)$ sehingga langkah penelusuran kunci bertambah ketika kedalaman pohon meningkat pada tabel berukuran besar. Di luar B-Tree, PostgreSQL juga menyediakan indeks *hash* dengan kompleksitas waktu rata-rata konstan $O(1)$ untuk pencarian kesetaraan nilai eksak. Sebelum PostgreSQL 10, indeks *hash* jarang dipakai pada server produksi karena perubahannya belum tercatat ke dalam *Write-Ahead Logging* (WAL) dan rentan rusak apabila sistem berhenti mendadak.

Keterbatasan tersebut diatasi mulai PostgreSQL 10 melalui pencatatan penuh ke WAL sehingga indeks *hash* kini bersifat *crash-safe* (The PostgreSQL Global Development Group, 2025; Rogov, 2023). Dari sisi penyimpanan, setiap entri indeks *hash* hanya menampung kode *hash* 32-bit (4 *byte*) sehingga ukuran berkasnya lebih hemat ruang dibandingkan indeks B-Tree yang harus menyimpan salinan nilai asli kolom (Rogov, 2023). Meskipun pembaruan ini sudah lama hadir, kajian empiris yang membandingkan langsung indeks *hash* modern dengan indeks B-Tree pada tabel transaksi PostgreSQL berskala besar masih terbatas. Studi terdahulu umumnya berfokus pada indeks B-Tree di MySQL atau masih memakai data uji berukuran kecil.

Penulisan Ilmiah ini membandingkan kinerja indeks B-Tree dan indeks *hash* pada PostgreSQL 17.0 menggunakan tabel uji berisi 100.000, 500.000, hingga 1.000.000 baris data sintetis. Evaluasi kinerja difokuskan pada dua tolok ukur utama, yakni waktu eksekusi kueri melalui `EXPLAIN (ANALYZE, BUFFERS)` dan efisiensi ukuran fisik berkas indeks pada media penyimpanan (*disk*), dilengkapi pencatatan metrik diagnostik berupa *Planning Time*, pembacaan blok *Shared Buffers*, serta jalur akses (*Scan Node*). Hasil pengujian ini diharapkan memberi rujukan teknis bagi administrator basis data dan pengembang aplikasi dalam menentukan tipe indeks pada kolom beridentitas unik.

---

## 1.2 Rumusan Masalah
Rumusan masalah yang dikaji dalam penelitian ini meliputi tiga pertanyaan utama:
1. Bagaimana merancang skema data sintetis pada tabel transaksional PostgreSQL sebagai lingkungan pengujian kinerja indeks yang terkontrol?
2. Bagaimana perbandingan waktu eksekusi kueri antara kondisi tanpa indeks (*sequential scan*), indeks B-Tree, dan indeks *hash* pada skala 100.000, 500.000, dan 1.000.000 baris data?
3. Bagaimana perbedaan ukuran fisik penyimpanan antara indeks B-Tree dan indeks *hash* pada tabel transaksional PostgreSQL?

---

## 1.3 Batasan Masalah
Ruang lingkup pengujian dibatasi pada ketentuan berikut:
1. Sistem Manajemen Basis Data (DBMS) menggunakan PostgreSQL 17.0 pada sistem operasi Windows 11 64-bit, dengan eksekusi kueri melalui klien `psql` (*Command Line Interface*) pada mode *single-worker* (`max_parallel_workers_per_gather = 0`) agar perbandingan antarperlakuan berjalan setara.
2. Objek uji berupa tabel transaksional `transaksi_pembayaran` yang diisi data sintetis (*synthetic data*).
3. Struktur indeks yang dievaluasi mencakup indeks B-Tree dan indeks *hash*, dengan pemindaian berurutan (*sequential scan*) sebagai pembanding dasar.
4. Indeks dipasang khusus pada kolom `kode_referensi` bertipe `VARCHAR(64)` dengan kardinalitas unik 100% dan panjang tetap 36 karakter.
5. Volume data pengujian terbagi atas tiga tingkatan, yakni 100.000, 500.000, dan 1.000.000 baris data.
6. Kueri uji memakai pola pencarian kesetaraan nilai eksak (`WHERE kode_referensi = ...`) pada 5 kunci sampel tersebar dalam kondisi *warm cache* yang dievaluasi melalui `EXPLAIN (ANALYZE, BUFFERS)`.
7. Parameter ukur utama mencakup waktu eksekusi kueri (*Execution Time* dalam milidetik) dan ukuran fisik berkas indeks (*Index Size* dalam *megabyte* [MB] atau *byte*) beserta perbandingannya terhadap ukuran tabel utama, dilengkapi metrik pendukung diagnostik berupa *Planning Time*, *Shared Buffers Hit*, *Shared Buffers Read*, dan jalur akses (*Scan Node*).
8. Penelitian ini tidak mencakup pengukuran beban operasi tulis (`INSERT`, `UPDATE`, `DELETE`), waktu pembangunan indeks (`CREATE INDEX`), skenario *cold cache*, uji pemulihan kegagalan (*crash recovery*) WAL, maupun kueri perbandingan rentang (`<`, `>`, `BETWEEN`), pengurutan (`ORDER BY`), dan pencocokan pola (`LIKE`).

---

## 1.4 Tujuan Penelitian
Penelitian ini bertujuan untuk:
1. Merancang dan membangkitkan skema data sintetis pada tabel transaksional PostgreSQL sebagai lingkungan uji yang stabil dan dapat direplikasi.
2. Menganalisis selisih waktu eksekusi kueri antara kondisi tanpa indeks, indeks B-Tree, dan indeks *hash* pada volume 100.000, 500.000, dan 1.000.000 baris data.
3. Mengukur dan membandingkan pemakaian ruang penyimpanan fisik antara indeks B-Tree dan indeks *hash* pada kolom bertipe data teks unik.

---

## 1.5 Manfaat Penelitian
Hasil penelitian ini diharapkan memberi kontribusi pada dua ranah berikut:
1. **Manfaat Teoretis:**  
   Penelitian ini menyajikan bukti empiris mengenai perbandingan kinerja indeks B-Tree dengan kompleksitas waktu $O(\log n)$ dan indeks *hash* dengan kompleksitas waktu $O(1)$ pada mesin PostgreSQL modern yang mendukung WAL *crash-safe*.
2. **Manfaat Praktis:**  
   Temuan pengujian menjadi acuan teknis bagi administrator basis data dan pengembang aplikasi saat memilih tipe indeks untuk kolom identitas unik tanpa membebani ruang penyimpanan.

---

## 1.6 Sistematika Penulisan
Naskah Penulisan Ilmiah ini disusun ke dalam lima bab:

* **BAB I PENDAHULUAN**  
  Bab pertama menguraikan latar belakang masalah latensi kueri transaksional, konsekuensi beban kerja pada indeks, celah kajian antara indeks B-Tree dan indeks *hash* di PostgreSQL, rumusan masalah, batasan masalah, tujuan, manfaat, serta sistematika penulisan.
* **BAB II LANDASAN TEORI**  
  Bab kedua memaparkan teori basis data relasional OLTP, arsitektur penyimpanan *heap*, *Shared Buffers*, dan pemeliharaan statistik `VACUUM ANALYZE` di PostgreSQL. Pembahasan dilanjutkan pada mekanisme indeks B-Tree dan indeks *hash* beserta kompleksitas waktunya, pembacaan rencana eksekusi melalui `EXPLAIN (ANALYZE, BUFFERS)` berikut konsep *warm cache*, *cold cache*, dan *ring buffer*, serta pembangkitan data sintetis dan kardinalitas kolom.
* **BAB III METODOLOGI PENELITIAN**  
  Bab ketiga menjelaskan tahapan eksperimen, spesifikasi perangkat dan parameter konfigurasi PostgreSQL, rancangan tabel `transaksi_pembayaran`, serta perintah SQL pembangkitan data sintetis bertingkat. Di dalamnya turut dirinci skenario pemasangan indeks, prosedur pengujian 5 kunci sampel pada *warm cache*, pengukuran ukuran berkas indeks dan tabel utama, hingga teknik analisis data.
* **BAB IV HASIL DAN PEMBAHASAN**  
  Bab keempat menyajikan hasil pengukuran waktu eksekusi kueri, jalur akses (*Scan Node*), pembacaan blok *Shared Buffers Hit* dan *Shared Buffers Read*, serta ukuran berkas indeks pada ketiga skenario volume data, diikuti analisis perbandingan kinerja indeks B-Tree terhadap indeks *hash*.
* **BAB V PENUTUP**  
  Bab terakhir merangkum kesimpulan yang menjawab rumusan masalah penelitian serta memuat saran pengembangan untuk pengujian indeks berikutnya.
