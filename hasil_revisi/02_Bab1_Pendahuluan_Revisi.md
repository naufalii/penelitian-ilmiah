# BAB I
# PENDAHULUAN

## 1.1 Latar Belakang
Aplikasi web dan layanan transaksi digital sangat bergantung pada kecepatan sistem basis data relasional dalam menangani beban kerja *Online Transaction Processing* (OLTP). Pada tahap awal operasional, pencarian baris data umumnya selesai dalam hitungan milidetik. Masalah mulai muncul ketika rekaman transaksi terus bertambah hingga mencapai ratusan ribu atau jutaan baris. Eksekusi kueri pembacaan melambat tajam, menahan koneksi klien lebih lama, hingga menyebabkan antrean permintaan pada sisi server.

Pembuatan indeks pada basis data lazim digunakan untuk menekan latensi pembacaan tersebut. Struktur ini bekerja mirip katalog rujukan, sehingga mesin basis data dapat menemukan baris tanpa memindai seluruh blok tabel melalui pemindaian berurutan (*sequential scan*). Meski mempercepat pembacaan, indeks tidak bebas dari konsekuensi beban kerja. Panggabean dan Azizah (2025) menunjukkan bahwa indeks pada kolom utama memang mempercepat kueri dan menghemat penggunaan CPU serta memori, tetapi memperlambat operasi *insert* maupun *update*. Beban tambahan ini timbul karena struktur indeks ikut diperbarui setiap kali baris ditambahkan atau diperbarui.

Beragam penelitian terdahulu telah menguji dampak pengindeksan tersebut. Yusfa dkk. (2025) menemukan bahwa sistem presensi daring kampus berjalan lambat ketika tabel belum memiliki indeks; penambahan indeks pada kolom kunci yang dievaluasi melalui `EXPLAIN` langsung menurunkan waktu proses kueri. Temuan serupa dilaporkan Rizky dan Zulfikar (2025) pada aplikasi *e-commerce* UMKM, di mana pengindeksan kolom pencarian dan normalisasi tabel mempercepat penelusuran produk beserta pencatatan transaksi. Untuk struktur indeks spesifik, Anwar dan Rozi (2024) mencatat bahwa indeks B-Tree pada MySQL mengurangi total waktu kueri Grafana dengan pemakaian ruang simpan yang tetap efisien, sementara Saputri dkk. (2023) menunjukkan keunggulan B-Tree dalam menekan durasi pencarian dan pengurutan data.

Pada sebagian besar DBMS relasional, B-Tree menjadi metode indeks bawaan. Struktur pohon berimbang ini bekerja dengan kompleksitas waktu pencarian logaritmik $O(\log n)$, sehingga langkah penelusuran kunci ikut bertambah ketika kedalaman cabang pohon meningkat pada tabel berkapasitas besar. PostgreSQL sebenarnya turut menyediakan indeks *hash* yang memiliki kompleksitas waktu rata-rata konstan $O(1)$ untuk pencarian kesetaraan nilai eksak. Sebelum rilis PostgreSQL 10, penggunaan indeks *hash* di lingkungan produksi kerap dihindari karena belum tercatat ke dalam *Write-Ahead Logging* (WAL) dan rentan rusak saat sistem mati mendadak.

Keterbatasan tersebut sudah teratasi sejak rilis PostgreSQL 10. Dukungan penuh pencatatan WAL membuat indeks *hash* kini bersifat *crash-safe* dan tahan terhadap kegagalan mendadak (Rogov, 2023; The PostgreSQL Global Development Group, 2025). Selain itu, setiap entri pada indeks *hash* hanya menampung kode *hash* 32-bit (4 *byte*), sehingga ukuran fisiknya lebih hemat ruang dibandingkan indeks B-Tree yang wajib menyimpan salinan nilai asli kolom (Rogov, 2023). Walaupun sudah lama diperbarui, kajian yang membandingkan langsung indeks *hash* modern terhadap indeks B-Tree pada tabel transaksi PostgreSQL berskala besar masih jarang dilakukan; penelitian terdahulu umumnya berfokus pada indeks B-Tree di MySQL atau memakai data uji berukuran kecil.

Penelitian dalam Penulisan Ilmiah ini membandingkan kinerja indeks B-Tree dan indeks *hash* pada lingkungan PostgreSQL 17.0. Tabel uji diisi 100.000, 500.000, hingga 1.000.000 baris data sintetis. Evaluasi kinerja indeks dalam penelitian ini mencakup dua dimensi utama, yakni kecepatan waktu eksekusi kueri melalui `EXPLAIN (ANALYZE, BUFFERS)` beserta efisiensi ukuran fisik berkas indeks pada media penyimpanan (*disk*), dilengkapi pencatatan metrik diagnostik berupa *Planning Time*, pembacaan blok *Shared Buffers*, dan jalur akses (*Scan Node*). Hasilnya diharapkan membantu administrator basis data dan pengembang aplikasi memilih tipe indeks untuk kolom beridentitas unik.

---

## 1.2 Rumusan Masalah
Rumusan masalah yang dikaji dalam penelitian ini mencakup tiga pertanyaan utama:
1. Bagaimana merancang skema data sintetis pada tabel transaksional PostgreSQL sebagai lingkungan pengujian kinerja indeks yang terkontrol?
2. Bagaimana perbandingan waktu eksekusi kueri antara kondisi tanpa indeks (*sequential scan*), indeks B-Tree, dan indeks *hash* pada skala 100.000, 500.000, dan 1.000.000 baris data?
3. Bagaimana perbedaan ukuran fisik penyimpanan antara indeks B-Tree dan indeks *hash* pada tabel transaksional PostgreSQL?

---

## 1.3 Batasan Masalah
Ruang lingkup pengujian dibatasi pada parameter berikut:
1. Sistem Manajemen Basis Data (DBMS) menggunakan PostgreSQL 17.0 pada sistem operasi Windows 11 64-bit, dengan eksekusi kueri dijalankan melalui klien `psql` (*Command Line Interface*) pada mode *single-worker* (`max_parallel_workers_per_gather = 0`) agar perbandingan antarperlakuan berjalan setara.
2. Objek uji berupa tabel transaksional `transaksi_pembayaran` yang diisi data sintetis (*synthetic data*).
3. Struktur indeks yang dievaluasi mencakup indeks B-Tree dan indeks *hash*, dengan pemindaian berurutan (*sequential scan*) sebagai pembanding dasar.
4. Indeks dipasang khusus pada kolom `kode_referensi` bertipe `VARCHAR(64)` dengan kardinalitas data unik 100% dan panjang karakter tetap 36 karakter.
5. Volume data pengujian terbagi ke dalam tiga tahap: 100.000 baris, 500.000 baris, dan 1.000.000 baris data.
6. Kueri uji memakai pola pencarian kesetaraan nilai eksak (`WHERE kode_referensi = ...`) pada 5 kunci sampel tersebar dalam kondisi *warm cache* yang dievaluasi melalui `EXPLAIN (ANALYZE, BUFFERS)`.
7. Parameter ukur utama mencakup waktu eksekusi kueri (*Execution Time* dalam milidetik) dan ukuran fisik berkas indeks (*Index Size* dalam Megabyte atau *byte*) beserta perbandingannya terhadap ukuran tabel utama, dilengkapi metrik pendukung diagnostik berupa *Planning Time*, *Shared Buffers Hit*, *Shared Buffers Read*, dan jalur akses (*Scan Node*).
8. Pengujian ini tidak mencakup pengukuran beban operasi tulis (`INSERT`, `UPDATE`, `DELETE`), waktu pembangunan indeks (`CREATE INDEX`), skenario *cold cache*, pengujian pemulihan kegagalan (*crash recovery*) WAL, maupun kueri perbandingan rentang (`<`, `>`, `BETWEEN`), pengurutan (`ORDER BY`), dan pencocokan pola (`LIKE`).

---

## 1.4 Tujuan Penelitian
Penelitian ini bertujuan untuk:
1. Merancang dan membangkitkan skema data sintetis pada tabel transaksional PostgreSQL sebagai lingkungan uji yang stabil dan dapat direplikasi.
2. Menganalisis selisih waktu eksekusi kueri antara kondisi tanpa indeks, indeks B-Tree, dan indeks *hash* pada volume 100.000, 500.000, dan 1.000.000 baris data.
3. Mengukur pemakaian ruang penyimpanan fisik antara indeks B-Tree dan indeks *hash* pada kolom bertipe data teks unik.

---

## 1.5 Manfaat Penelitian
Hasil penelitian ini diharapkan memberi manfaat pada dua ranah berikut:
1. **Manfaat Teoretis:**  
   Penelitian ini menyajikan bukti empiris mengenai perbandingan kinerja indeks B-Tree dengan kompleksitas waktu $O(\log n)$ dan indeks *hash* dengan kompleksitas waktu $O(1)$ pada mesin PostgreSQL modern yang mendukung WAL *crash-safe*.
2. **Manfaat Praktis:**  
   Temuan pengujian dapat dijadikan acuan teknis bagi administrator basis data dan pengembang aplikasi saat memilih indeks untuk kolom identitas unik tanpa membebani ruang penyimpanan.

---

## 1.6 Sistematika Penulisan
Naskah Penulisan Ilmiah ini disusun ke dalam lima bab:

* **BAB I PENDAHULUAN**  
  Bab pertama menguraikan latar belakang masalah latensi kueri transaksional, konsekuensi beban kerja pada indeks, celah kajian antara indeks B-Tree dan indeks *hash* di PostgreSQL, rumusan masalah, batasan masalah, tujuan, manfaat, serta sistematika penulisan.
* **BAB II LANDASAN TEORI**  
  Bab kedua memaparkan landasan teori yang meliputi konsep basis data relasional OLTP, arsitektur penyimpanan *heap*, *Shared Buffers*, dan pemeliharaan statistik `VACUUM ANALYZE` di PostgreSQL, cara kerja struktur indeks B-Tree dan indeks *hash* beserta kompleksitas waktunya, pembacaan rencana eksekusi melalui `EXPLAIN (ANALYZE, BUFFERS)` berikut konsep *warm/cold cache* dan *ring buffer*, serta pembangkitan data sintetis dan kardinalitas kolom.
* **BAB III METODOLOGI PENELITIAN**  
  Pada bab ketiga dijelaskan tahapan eksperimen, spesifikasi perangkat dan parameter konfigurasi PostgreSQL, rancangan tabel `transaksi_pembayaran`, perintah SQL pembangkitan data sintetis bertingkat, skenario pemasangan indeks, prosedur pengujian 5 kunci sampel pada *warm cache*, pengukuran ukuran berkas indeks dan tabel utama, hingga teknik analisis data.
* **BAB IV HASIL DAN PEMBAHASAN**  
  Bab keempat menyajikan hasil pengukuran waktu eksekusi kueri, jalur akses (*Scan Node*), pembacaan blok *Shared Buffers Hit* dan *Shared Buffers Read*, serta ukuran berkas indeks pada ketiga skenario volume data, diikuti analisis perbandingan kinerja indeks B-Tree terhadap indeks *hash*.
* **BAB V PENUTUP**  
  Bab terakhir merangkum kesimpulan yang menjawab rumusan masalah penelitian dan memuat saran pengembangan untuk pengujian indeks selanjutnya.
