# BAB II
# LANDASAN TEORI

## 2.1 Basis Data Relasional dan Sistem Transaksional (OLTP)
Model basis data relasional menyimpan data dalam tabel dua dimensi berisi baris dan kolom yang saling berelasi (Connolly & Begg, 2015). Menurut Fathansyah (2018), struktur tabel tersebut memudahkan pengelolaan serta pengambilan kembali data sekaligus mencegah duplikasi rekaman. Pada aplikasi produksi, RDBMS umumnya melayani ribuan operasi baca-tulis pendek yang masuk bersamaan setiap hari. Pola beban kerja ini dikenal sebagai *Online Transaction Processing* (OLTP). Rancangan tabel maupun kueri yang belum tertata pada lingkungan OLTP menghambat pencarian data dan pencatatan transaksi (Rizky & Zulfikar, 2025). Untuk menjaga keutuhan data di tengah transaksi padat, mesin basis data menerapkan empat sifat transaksi ACID, yakni *Atomicity*, *Consistency*, *Isolation*, dan *Durability* (Silberschatz dkk., 2019).

Pada tingkat penyimpanan fisik, PostgreSQL menyimpan baris tabel ke dalam berkas *heap file*. Rogov (2023) menjelaskan bahwa setiap berkas terbagi atas blok berukuran tetap 8 *kilobyte* (KB) bernama *pages*. Rekaman baru ditempatkan pada ruang halaman yang masih kosong, lalu setiap baris diberi penunjuk alamat fisik *Tuple Identifier* (TID) berisi pasangan nomor blok halaman dan nomor urut baris di dalamnya.

Ketika membaca maupun memodifikasi halaman tabel, PostgreSQL memanfaatkan ruang memori penyangga *Shared Buffers* di RAM sebelum mengakses media penyimpanan fisik (*disk*) (Suzuki, 2024). Pembacaan blok di memori ini berlangsung sangat cepat. Setiap perubahan pada halaman tabel ataupun indeks juga dicatat terlebih dahulu ke log transaksi *Write-Ahead Logging* (WAL) sebelum ditulis ke media penyimpanan agar basis data dapat dipulihkan apabila server berhenti mendadak (Suzuki, 2024). Pemilihan jalur akses kueri sendiri ditangani oleh *Query Planner* dan *Optimizer*, yang membaca statistik katalog tabel untuk menghitung taksiran biaya komputasi terendah sebelum kueri dijalankan (Dombrovskaya dkk., 2021). Setelah pengisian data besar atau perubahan indeks, perintah `ANALYZE` memperbarui statistik distribusi kolom pada katalog sistem `pg_statistic` agar estimasi biaya tersebut tetap akurat. Sementara itu, perintah `VACUUM ANALYZE` turut membangun *visibility map* dan menetapkan *hint bits* pada halaman *heap* sehingga kueri pembacaan berikutnya tidak terbebani operasi pemeliharaan halaman tambahan (The PostgreSQL Global Development Group, 2025; Rogov, 2023).

---

## 2.2 Konsep Pengindeksan Basis Data
Indeks basis data merupakan struktur data tambahan di luar tabel utama untuk mempercepat pencarian baris berdasarkan nilai kolom tertentu (Silberschatz dkk., 2019). Tanpa indeks, PostgreSQL menjalankan *Sequential Scan* dengan membaca seluruh halaman tabel satu per satu dari awal hingga akhir demi mencocokkan syarat klausa `WHERE` (Suzuki, 2024). Fathansyah (2018) mengibaratkan indeks seperti daftar istilah di halaman belakang buku cetak yang memungkinkan pembaca langsung membuka nomor halaman topik tanpa membalik seluruh isi buku.

Jika sebuah kolom telah memiliki indeks, *Query Optimizer* PostgreSQL dapat mengganti jalur *Sequential Scan* menjadi *Index Scan* atau *Bitmap Index Scan*. Eksekutor kueri menelusuri berkas indeks untuk memperoleh alamat TID, kemudian langsung menuju blok halaman terkait pada *heap table* (Rogov, 2023). Pada pencarian kesetaraan nilai tunggal berkardinalitas tinggi yang mengembalikan satu baris, *Query Optimizer* umumnya memilih *Index Scan* untuk langsung membaca halaman *heap* sasaran; sebaliknya, *Bitmap Index Scan* biasa dipilih ketika baris hasil berjumlah banyak dan tersebar pada beberapa halaman (Dombrovskaya dkk., 2021; Rogov, 2023). Jumlah blok yang dimuat ke memori pun berkurang. Perbedaan jalur akses ini berpengaruh nyata pada aplikasi web karena ketiadaan indeks sering menjadi penyebab lambatnya pemrosesan kueri pengguna (Yusfa dkk., 2025).

Percepatan kueri `SELECT` tersebut membawa konsekuensi pada beban tulis. Setiap operasi *insert*, *update*, maupun *delete* pada tabel utama mengharuskan mesin basis data ikut memperbarui halaman indeks terkait dalam transaksi yang sama (Silberschatz dkk., 2019). Panggabean dan Azizah (2025) mencatat bahwa tambahan beban tulis ini perlu diperhitungkan sejak tahap perancangan dengan menimbang rasio frekuensi baca terhadap tulis pada kolom kandidat indeks.

Di PostgreSQL, penerapan kendala (*constraint*) `PRIMARY KEY` maupun `UNIQUE` pada suatu kolom otomatis membentuk indeks B-Tree implisit di latar belakang untuk menegakkan keunikan data (The PostgreSQL Global Development Group, 2025). Sifat ini perlu diperhatikan dalam perancangan eksperimen agar indeks bawaan tersebut tidak mengganggu isolasi pengujian kondisi tanpa indeks maupun evaluasi indeks sekunder lain pada kolom uji.

---

## 2.3 Struktur dan Karakteristik Indeks B-Tree
Apabila perintah `CREATE INDEX` dijalankan tanpa menyebutkan metode akses, PostgreSQL otomatis membentuk indeks B-Tree sebagai indeks bawaan (The PostgreSQL Global Development Group, 2025). Struktur B-Tree menyusun nilai kunci ke dalam pohon berimbang bertingkat yang terdiri atas simpul akar (*Root Node*), simpul cabang internal, dan simpul daun (*Leaf Nodes*) penyimpan alamat TID menuju baris fisik di *heap table* (Silberschatz dkk., 2019). Susunan hierarki simpul B-Tree pada PostgreSQL ditunjukkan pada Gambar 2.1.

```
[Gambar 2.1 Struktur Arsitektur B-Tree Index pada PostgreSQL]
(Posisi rujukan berkas gambar: image/2.3.jpg)
```

Seluruh simpul daun berada pada kedalaman yang sama dari simpul akar. Karena jarak tempuh dari akar ke daun selalu seragam, kompleksitas waktu pencarian B-Tree tumbuh logaritmik sebesar $O(\log n)$ terhadap jumlah baris data (Connolly & Begg, 2015). Implementasi B-Tree di PostgreSQL menggunakan varian algoritma Lehman dan Yao sehingga banyak sesi transaksi dapat membaca maupun membelah simpul pohon secara bersamaan tanpa mengunci seluruh berkas indeks (Rogov, 2023). Simpul-simpul daun juga saling tertaut melalui senarai berantai ganda (*doubly-linked list*) yang mendukung pemindaian berurutan ke arah naik (*ascending*) maupun turun (*descending*).

Urutan kunci yang terjaga di tingkat simpul daun membuat indeks B-Tree sesuai untuk beragam operator kueri. Saputri dkk. (2023) menunjukkan bahwa penerapan indeks B-Tree menurunkan waktu eksekusi kueri pencarian dan pengurutan data dibandingkan tabel tanpa indeks. Selain kesetaraan eksak (`=`), B-Tree mendukung perbandingan rentang (`<`, `<=`, `>`, `>=`, `BETWEEN`), pengurutan `ORDER BY`, hingga pencocokan awalan teks `LIKE 'teks%'` (The PostgreSQL Global Development Group, 2025). Anwar dan Rozi (2024) juga melaporkan penurunan total waktu kueri melalui indeks B-Tree di MySQL dengan pemakaian ruang penyimpanan yang tetap terjaga. Namun, setiap simpul B-Tree wajib menyimpan salinan nilai asli kolom demi mempertahankan urutan kunci sehingga ukuran berkas indeks meningkat cepat apabila dipasang pada kolom teks panjang (Rogov, 2023).

---

## 2.4 Struktur dan Karakteristik Indeks *Hash*
Berbeda dengan struktur pohon berjenjang, indeks *hash* memetakan nilai kunci menggunakan perhitungan fungsi matematis secara langsung (Elmasri & Navathe, 2016). Nilai asli kolom tidak disimpan di dalam berkas indeks. Mesin PostgreSQL mengolah masukan melalui fungsi *hash* internal menjadi kode bilangan bulat 32-bit (4 *byte*), lalu menempatkannya ke keranjang penyimpanan (*Hash Buckets*) berisi daftar TID menuju baris di *heap table* (Rogov, 2023). Mekanisme pemetaan kunci ke dalam keranjang *hash* ditunjukkan pada Gambar 2.2.

```
[Gambar 2.2 Mekanisme Pemetaan Kunci pada Hash Index di PostgreSQL]
(Posisi rujukan berkas gambar: image/2.4.jpg)
```

Melalui pemetaan fungsi *hash* tersebut, pencarian kunci memiliki kompleksitas waktu rata-rata konstan sebesar $O(1)$ (Silberschatz dkk., 2019). Eksekutor kueri langsung menuju nomor *bucket* sasaran tanpa melewati simpul perantara sehingga waktu tanggap pencarian tunggal tetap stabil meskipun jumlah baris tabel bertambah besar. Apabila suatu *bucket* penuh atau terjadi benturan nilai yang sama (*hash collision*), PostgreSQL menautkan halaman luapan (*overflow pages*) dan memecah keranjang sesuai kebutuhan kapasitas (Elmasri & Navathe, 2016).

Karena setiap entri hanya memuat kode 4 *byte*, ukuran fisik berkas indeks *hash* umumnya lebih ramping dibandingkan indeks B-Tree, terutama pada kolom teks panjang seperti nomor resi maupun kode referensi pembayaran (Rogov, 2023). Keluaran *hash* yang bersifat acak meniadakan urutan asli data. Akibatnya, indeks *hash* hanya melayani operator kesetaraan eksak (`=`) dan tidak dapat digunakan untuk filter rentang nilai ataupun klausa `ORDER BY` (The PostgreSQL Global Development Group, 2025). Sebelum PostgreSQL 10, indeks *hash* jarang dipakai pada server produksi karena perubahannya belum tercatat ke dalam *Write-Ahead Logging* sehingga berkas indeks berisiko rusak apabila server berhenti mendadak. Mulai PostgreSQL 10 ke atas, indeks *hash* telah mendukung pencatatan WAL penuh (*crash-safe*) serta replikasi basis data sehingga perubahannya dapat dipulihkan dari kegagalan sistem dan aman dipakai berdampingan dengan indeks B-Tree pada beban kerja transaksional (The PostgreSQL Global Development Group, 2025).

---

## 2.5 Evaluasi Kinerja Kueri dan Ukuran Penyimpanan
Waktu eksekusi kueri perlu diukur langsung di sisi mesin basis data agar hasilnya bebas dari jeda jaringan aplikasi klien (Dombrovskaya dkk., 2021). Pada basis data relasional, pemeriksaan rencana eksekusi kueri dilakukan menggunakan perintah `EXPLAIN`. Keluaran perintah tersebut memastikan apakah *Query Optimizer* benar-benar memanfaatkan indeks yang terpasang atau tetap memindai tabel penuh (Yusfa dkk., 2025).

Di PostgreSQL, pengukuran waktu aktual memakai sintaks `EXPLAIN (ANALYZE, BUFFERS)`. Opsi `ANALYZE` menjalankan kueri sampai selesai dan menampilkan dua durasi utama dalam milidetik (The PostgreSQL Global Development Group, 2025):
1. ***Planning Time*:** Lama waktu yang dipakai *Query Optimizer* untuk membaca statistik tabel dan menyusun rencana eksekusi termurah.
2. ***Execution Time*:** Durasi aktual sejak eksekutor memindai indeks serta mengambil halaman tabel hingga seluruh baris hasil selesai dikirim.

Opsi `BUFFERS` melacak pembacaan blok memori 8 KB pada *Shared Buffers* (Rogov, 2023). Indikator *shared hit* menghitung blok yang langsung ditemukan di RAM dalam *Shared Buffers*, sedangkan *shared read* menghitung blok yang harus diambil dari *cache* sistem operasi atau media penyimpanan fisik.

Kedua indikator memori tersebut bergantung pada kondisi *cache* saat kueri dieksekusi. Pada kondisi *cold cache*, halaman tabel dan indeks belum tersedia di *Shared Buffers* sehingga pembacaan awal memicu *shared read* tinggi dan durasi eksekusi lebih lama. Pada kondisi *warm cache* setelah eksekusi pemanasan, halaman sasaran telah tersimpan di memori sehingga pengukuran berulang lebih stabil dari fluktuasi I/O fisik (Dombrovskaya dkk., 2021; Rogov, 2023). Namun, ketika *Sequential Scan* membaca tabel yang ukurannya melampaui 25% kapasitas `shared_buffers`, PostgreSQL menerapkan strategi akses penyangga (*buffer access strategy*) berupa *ring buffer* berukuran 256 KB agar pemindaian tabel besar tidak menggusur seluruh isi *Shared Buffers* (Rogov, 2023; Suzuki, 2024). Akibatnya, *Sequential Scan* pada tabel besar tetap menghasilkan *shared read* dominan meskipun kueri diulang pada kondisi *warm cache* sehingga *shared hit* dan *shared read* perlu dicatat bersamaan untuk membaca pola akses memori secara utuh.

Selain waktu eksekusi, efisiensi ruang penyimpanan indeks diukur menggunakan fungsi katalog bawaan `pg_relation_size('nama_indeks')` yang mengembalikan ukuran berkas fisik dalam satuan *byte*, dilengkapi `pg_size_pretty()` untuk menampilkannya dalam satuan *kilobyte* (KB) atau *megabyte* (MB) (The PostgreSQL Global Development Group, 2025). Berbeda dengan `pg_indexes_size()` yang menjumlahkan seluruh indeks pada satu tabel termasuk indeks *Primary Key*, pemanggilan `pg_relation_size()` pada nama indeks spesifik mengukur satu berkas indeks secara terisolasi. Fungsi yang sama dapat diterapkan pada nama tabel utama untuk memperoleh ukuran berkas *heap* sebagai pembanding proporsi ruang penyimpanan (The PostgreSQL Global Development Group, 2025). Berkas indeks berukuran kecil lebih mudah bertahan di dalam *Shared Buffers* RAM dan menekan frekuensi akses baca ke media penyimpanan (Dombrovskaya dkk., 2021).

---

## 2.6 Pembangkitan Skema Data Sintetis
Perbedaan perilaku waktu antara kompleksitas $O(\log n)$ pada indeks B-Tree dan $O(1)$ pada indeks *hash* baru tampak jelas ketika tabel memuat baris dalam jumlah besar. Pada tabel kecil, *Query Optimizer* PostgreSQL sering mengabaikan indeks dan memilih *Sequential Scan* karena biaya pembacaan beberapa halaman tabel sekaligus lebih rendah dibandingkan membuka halaman indeks terpisah (Dombrovskaya dkk., 2021). Dalam praktik, data transaksi asli perusahaan dibatasi ketentuan privasi pelanggan.

Untuk menjalankan pengujian berskala besar tanpa melanggar privasi, eksperimen basis data lazim memakai data sintetis yang dibangkitkan melalui skrip SQL menyerupai struktur tipe data dan sebaran nilai transaksi nyata. Yusfa dkk. (2025) menerapkan pendekatan serupa melalui pemakaian data sintetis saat menguji kinerja indeks pada prototipe basis data. Dengan membangkitkan data sendiri, jumlah baris tabel dapat diatur bertingkat mengikuti skenario eksperimen.

Di PostgreSQL, jutaan baris uji dapat dibentuk dalam satu pernyataan SQL menggunakan fungsi himpunan `generate_series(awal, akhir)` (The PostgreSQL Global Development Group, 2025). Fungsi tersebut lazim dipadukan dengan `random()` untuk mengacak angka nominal dan tipe `INTERVAL` untuk menyebarkan waktu transaksi, sedangkan kode referensi unik dibentuk memakai fungsi *hash* kriptografis `md5()`.

Pada perancangan tabel uji, perilaku indeks turut ditentukan oleh kardinalitas kolom, yakni derajat keunikan nilai di dalam suatu atribut (Connolly & Begg, 2015). Kolom kode referensi memiliki kardinalitas tinggi karena setiap barisnya unik, sedangkan kolom status transaksi hanya memuat sedikit variasi nilai berulang. Pemasangan indeks pada kolom berkardinalitas tinggi mendorong *Query Optimizer* memilih pembacaan indeks saat menangani kueri kesetaraan nilai eksak.
