# BAB II
# LANDASAN TEORI

## 2.1 Basis Data Relasional dan Sistem Transaksional (OLTP)
Model basis data relasional menyusun data ke dalam tabel dua dimensi yang terdiri atas baris dan kolom yang saling berelasi (Connolly & Begg, 2015). Menurut Fathansyah (2018), struktur tabel tersebut memudahkan pengelolaan serta pengambilan kembali data sekaligus mencegah duplikasi rekaman. Pada aplikasi produksi, RDBMS umumnya melayani ribuan operasi baca-tulis pendek yang masuk bersamaan setiap hari. Pola beban kerja ini dikenal sebagai *Online Transaction Processing* (OLTP). Rancangan tabel maupun kueri yang belum tertata pada lingkungan OLTP akan menghambat pencarian data dan pencatatan transaksi (Rizky & Zulfikar, 2025). Agar data tetap utuh di tengah transaksi padat, mesin basis data menerapkan empat sifat transaksi ACID, yakni *Atomicity*, *Consistency*, *Isolation*, dan *Durability* (Silberschatz dkk., 2019).

Di tingkat penyimpanan fisik, PostgreSQL menaruh baris tabel ke dalam berkas *heap file*. Rogov (2023) menjelaskan bahwa setiap berkas terbagi atas blok berukuran tetap 8 Kilobyte (KB) bernama *pages*. Rekaman baru ditempatkan pada ruang halaman yang masih kosong. Setiap baris lalu diberi penunjuk alamat fisik *Tuple Identifier* (TID) yang menyimpan pasangan nomor blok halaman dan nomor urut baris di dalamnya.

Saat membaca maupun memodifikasi halaman tabel, PostgreSQL memanfaatkan ruang memori penyangga *Shared Buffers* di RAM sebelum berinteraksi dengan media penyimpanan fisik (*disk*) (Suzuki, 2024). Akses blok di memori ini berlangsung sangat singkat. Setiap modifikasi pada halaman tabel ataupun indeks juga dicatat lebih dulu ke log transaksi *Write-Ahead Logging* (WAL) sebelum ditulis ke media penyimpanan supaya basis data dapat dipulihkan apabila server berhenti mendadak (Suzuki, 2024). Adapun pemilihan jalur akses kueri ditangani oleh *Query Planner* dan *Optimizer*, yang membaca statistik katalog tabel untuk mencari taksiran biaya komputasi paling rendah sebelum kueri dijalankan (Dombrovskaya dkk., 2021). Agar estimasi biaya tersebut akurat setelah pengisian data besar atau perubahan struktur indeks, PostgreSQL menyediakan perintah `ANALYZE` untuk memperbarui statistik distribusi kolom pada katalog sistem `pg_statistic`, serta `VACUUM ANALYZE` yang sekaligus membangun *visibility map* dan menetapkan *hint bits* pada halaman *heap* agar kueri pembacaan berikutnya tidak terbebani operasi pemeliharaan halaman tambahan (Rogov, 2023; The PostgreSQL Global Development Group, 2025).

---

## 2.2 Konsep Pengindeksan Basis Data
Indeks basis data merupakan struktur data tambahan di luar tabel utama yang dibuat khusus untuk mempercepat pencarian baris berdasarkan nilai kolom tertentu (Silberschatz dkk., 2019). Tanpa indeks, PostgreSQL harus menjalankan *Sequential Scan*. Seluruh halaman tabel dibaca satu per satu dari awal sampai akhir demi mencocokkan syarat pada klausa `WHERE` (Suzuki, 2024). Fathansyah (2018) menyamakan cara kerja indeks dengan daftar kata di halaman belakang buku cetak, di mana pembaca bisa langsung membuka nomor halaman topik yang dicari tanpa membalik seluruh isi buku.

Saat sebuah kolom telah memiliki indeks, *Query Optimizer* PostgreSQL dapat mengganti jalur *Sequential Scan* menjadi *Index Scan* atau *Bitmap Index Scan*. Eksekutor kueri cukup menelusuri berkas indeks untuk mengambil alamat TID, kemudian langsung menuju blok halaman terkait pada *heap table* (Rogov, 2023). Pada pencarian kesetaraan nilai tunggal berkardinalitas tinggi yang hanya mengembalikan satu baris, *Query Optimizer* umumnya memilih *Index Scan* untuk langsung membaca halaman *heap* sasaran, sedangkan *Bitmap Index Scan* biasanya dipilih ketika jumlah baris hasil relatif banyak dan tersebar di sejumlah halaman (Dombrovskaya dkk., 2021; Rogov, 2023). Jumlah blok yang dimuat ke memori pun turun jauh. Perbedaan jalur akses ini berdampak besar pada aplikasi web; ketiadaan indeks tercatat sering menjadi penyebab lambatnya pemrosesan kueri pengguna (Yusfa dkk., 2025).

Di balik percepatan kueri `SELECT`, pemasangan indeks membawa konsekuensi pada beban tulis. Setiap operasi *insert*, *update*, maupun *delete* pada tabel utama mengharuskan mesin basis data ikut memperbarui halaman indeks yang terhubung pada transaksi yang sama (Silberschatz dkk., 2019). Panggabean dan Azizah (2025) mencatat bahwa tambahan kerja tulis ini perlu dipertimbangkan sejak tahap perancangan dengan menimbang porsi frekuensi baca terhadap tulis pada kolom kandidat indeks.

Dalam implementasi PostgreSQL, definisi kendala (*constraint*) `PRIMARY KEY` dan `UNIQUE` pada suatu kolom secara otomatis membentuk indeks B-Tree implisit di latar belakang untuk menegakkan keunikan data (The PostgreSQL Global Development Group, 2025). Karakteristik ini perlu diperhitungkan pada perancangan eksperimen basis data agar keberadaan indeks bawaan tidak mengganggu isolasi pengujian kondisi tanpa indeks maupun evaluasi indeks sekunder lainnya pada kolom uji.

---

## 2.3 Struktur dan Karakteristik Indeks B-Tree
Apabila perintah `CREATE INDEX` dieksekusi tanpa menyebutkan jenis metode akses, PostgreSQL otomatis membentuk indeks B-Tree sebagai indeks bawaan (The PostgreSQL Global Development Group, 2025). Struktur B-Tree menata nilai kunci ke dalam pohon berimbang bertingkat yang terbagi atas simpul akar (*Root Node*), simpul cabang internal, serta simpul daun (*Leaf Nodes*) yang menyimpan alamat TID menuju baris fisik di *heap table* (Silberschatz dkk., 2019). Susunan hierarki simpul B-Tree pada PostgreSQL ditunjukkan pada Gambar 2.1.

```
[Gambar 2.1 Struktur Arsitektur B-Tree Index pada PostgreSQL]
(Posisi rujukan berkas gambar: image/2.3.jpg)
```

Seluruh simpul daun terletak pada kedalaman yang sama dari simpul akar. Karena jarak tempuh dari akar ke daun selalu seragam, kompleksitas waktu pencarian B-Tree tumbuh logaritmik sebesar $O(\log n)$ terhadap jumlah baris data (Connolly & Begg, 2015). Implementasi B-Tree di PostgreSQL memakai varian algoritma Lehman dan Yao agar banyak sesi transaksi dapat membaca maupun membelah simpul pohon pada waktu bersamaan tanpa mengunci berkas indeks utuh (Rogov, 2023). Simpul-simpul daun juga saling bertaut melalui senarai berantai ganda (*doubly-linked list*) yang mendukung pembacaan berurutan ke arah naik (*ascending*) ataupun turun (*descending*).

Urutan kunci yang terjaga di tingkat simpul daun membuat indeks B-Tree cocok menangani beragam operator kueri. Saputri dkk. (2023) menunjukkan bahwa penerapan indeks B-Tree menurunkan waktu eksekusi pada kueri pencarian dan pengurutan data dibandingkan tabel tanpa indeks. Selain kesetaraan eksak (`=`), B-Tree melayani perbandingan rentang (`<`, `<=`, `>`, `>=`, `BETWEEN`), pengurutan `ORDER BY`, hingga pencocokan awalan teks `LIKE 'teks%'` (The PostgreSQL Global Development Group, 2025). Anwar dan Rozi (2024) turut melaporkan penghematan total waktu kueri berkat indeks B-Tree di MySQL dengan pemakaian ruang simpan yang tetap terjaga. Meski begitu, tiap simpul B-Tree harus menyimpan salinan nilai asli kolom demi mempertahankan urutan kunci, sehingga ukuran berkas indeks bisa membesar cukup cepat bila dipasang pada kolom teks panjang (Rogov, 2023).

---

## 2.4 Struktur dan Karakteristik Indeks *Hash*
Berbeda cara kerjanya dari pohon berjenjang, indeks *hash* memetakan nilai kunci menggunakan perhitungan fungsi matematis langsung (Elmasri & Navathe, 2016). Nilai asli kolom tidak ikut disimpan di dalam berkas indeks. Mesin PostgreSQL mengolah nilai masukan melalui fungsi *hash* internal menjadi kode bilangan bulat 32-bit (4 *byte*), lalu menempatkannya ke keranjang penyimpanan (*Hash Buckets*) yang berisi daftar TID menuju baris di *heap table* (Rogov, 2023). Mekanisme pemetaan kunci ke dalam keranjang *hash* dapat dilihat pada Gambar 2.2.

```
[Gambar 2.2 Mekanisme Pemetaan Kunci pada Hash Index di PostgreSQL]
(Posisi rujukan berkas gambar: image/2.4.jpg)
```

Melalui perhitungan fungsi *hash* tersebut, pencarian kunci memiliki kompleksitas waktu rata-rata konstan sebesar $O(1)$ (Silberschatz dkk., 2019). Eksekutor kueri langsung mengakses nomor *bucket* sasaran. Tanpa melewati simpul perantara, waktu tanggap pencarian tunggal tetap stabil meskipun jumlah baris tabel membesar. Ketika sebuah *bucket* penuh atau muncul benturan nilai yang sama (*hash collision*), PostgreSQL menyambungkan halaman luapan (*overflow pages*) dan memecah keranjang sesuai kebutuhan kapasitas (Elmasri & Navathe, 2016).

Karena tiap entri hanya berisi kode 4 *byte*, ukuran fisik berkas indeks *hash* umumnya jauh lebih ramping dibandingkan indeks B-Tree, terlebih pada kolom teks panjang seperti nomor resi, token sesi, atau kode referensi pembayaran (Rogov, 2023). Sifat acak keluaran *hash* meniadakan urutan asli data. Akibatnya, indeks *hash* hanya melayani operator kesetaraan eksak (`=`) dan tidak bisa dipakai untuk filter rentang nilai maupun klausa `ORDER BY` (The PostgreSQL Global Development Group, 2025). Sebelum PostgreSQL 10, metode indeks ini jarang dipakai di server produksi sebab perubahannya belum masuk ke catatan *Write-Ahead Logging*. Sejak PostgreSQL 10 ke atas, indeks *hash* sudah mendukung WAL *crash-safe* serta replikasi basis data sehingga aman digunakan berdampingan dengan indeks B-Tree pada beban kerja transaksional (The PostgreSQL Global Development Group, 2025).

---

## 2.5 Evaluasi Kinerja Kueri dan Ukuran Penyimpanan
Waktu eksekusi kueri perlu diukur langsung di sisi mesin basis data supaya hasilnya bebas dari tambahan jeda jaringan aplikasi klien (Dombrovskaya dkk., 2021). Pada basis data relasional, pemeriksaan rencana kerja kueri dilakukan menggunakan perintah `EXPLAIN`. Dari keluaran perintah tersebut dapat dipastikan apakah *Query Optimizer* benar-benar memilih indeks yang terpasang atau tetap memindai tabel penuh (Yusfa dkk., 2025).

Di PostgreSQL, pengujian waktu aktual menggunakan sintaks `EXPLAIN (ANALYZE, BUFFERS)`. Opsi `ANALYZE` membuat kueri benar-benar dieksekusi sampai selesai dan menampilkan dua angka durasi utama dalam milidetik (The PostgreSQL Global Development Group, 2025):
1. ***Planning Time*:** Lama waktu yang dipakai *Query Optimizer* saat membaca statistik tabel dan menyusun rencana eksekusi termurah.
2. ***Execution Time*:** Durasi aktual sejak eksekutor memindai indeks dan mengambil halaman tabel hingga seluruh baris hasil selesai dikirim.

Opsi `BUFFERS` melacak akses blok memori 8 KB pada *Shared Buffers* (Rogov, 2023). Keluarannya memisahkan dua indikator pembacaan. Angka *shared hit* menghitung blok yang langsung ditemukan di RAM dalam *Shared Buffers*, sedangkan *shared read* menghitung blok yang perlu diambil dari *cache* sistem operasi atau media penyimpanan fisik.

Perilaku kedua indikator tersebut erat kaitannya dengan kondisi *cache* saat pengujian berlangsung. Pada kondisi *cold cache*, halaman tabel dan indeks belum tersimpan di *Shared Buffers* sehingga pembacaan awal menimbulkan lonjakan *shared read* dan waktu eksekusi lebih tinggi; sebaliknya, pada kondisi *warm cache* (setelah melewati eksekusi pemanasan), halaman yang sering diakses telah berada di memori sehingga pengujian berulang lebih stabil dari fluktuasi I/O fisik (Dombrovskaya dkk., 2021; Rogov, 2023). Meskipun demikian, PostgreSQL menerapkan strategi akses penyangga (*buffer access strategy*) berupa *ring buffer* berukuran kecil (256 KB) ketika *Sequential Scan* membaca tabel yang ukurannya melampaui seperempat (25%) kapasitas `shared_buffers`, agar pemindaian tabel besar tidak menggusur seluruh isi *Shared Buffers* (Rogov, 2023; Suzuki, 2024). Oleh sebab itu, *Sequential Scan* pada tabel berukuran besar tetap memunculkan angka *shared read* yang dominan meskipun kueri diulang pada kondisi *warm cache*, sehingga pencatatan *shared hit* dan *shared read* secara bersamaan diperlukan untuk membaca pola akses memori secara akurat.

Efisiensi ruang simpan indeks turut diukur dalam evaluasi ini. PostgreSQL menyediakan fungsi katalog bawaan `pg_relation_size('nama_indeks')` yang mengembalikan ukuran berkas fisik dalam satuan *byte*, dilengkapi `pg_size_pretty()` untuk mengubah tampilannya ke satuan Kilobyte (KB) atau Megabyte (MB) (The PostgreSQL Global Development Group, 2025). Penggunaan `pg_relation_size()` pada nama indeks spesifik mengukur berkas indeks tersebut secara terisolasi—berbeda dengan `pg_indexes_size()` yang menjumlahkan seluruh indeks pada satu tabel termasuk indeks *Primary Key*—serta dapat pula dipanggil pada nama tabel utama untuk memperoleh pembanding proporsi ruang penyimpanan (The PostgreSQL Global Development Group, 2025). Berkas indeks yang berukuran kecil lebih mudah bertahan di dalam *Shared Buffers* RAM dan mengurangi frekuensi akses baca ke media penyimpanan (Dombrovskaya dkk., 2021).

---

## 2.6 Pembangkitan Skema Data Sintetis
Perbedaan karakteristik waktu antara kompleksitas $O(\log n)$ milik indeks B-Tree dan $O(1)$ milik indeks *hash* baru terlihat jelas ketika tabel menampung baris dalam jumlah besar. Pada tabel berukuran kecil, *Query Optimizer* PostgreSQL sering mengabaikan indeks dan memilih *Sequential Scan* karena ongkos baca beberapa halaman tabel sekaligus dihitung lebih murah dibandingkan membuka halaman indeks terpisah (Dombrovskaya dkk., 2021). Namun, data transaksi asli perusahaan dibatasi aturan privasi pelanggan.

Untuk memenuhi kebutuhan uji berskala besar tanpa melanggar privasi, eksperimen basis data lazim memakai data sintetis yang dibangkitkan melalui skrip SQL agar menyerupai struktur tipe data dan sebaran nilai transaksi nyata. Yusfa dkk. (2025) menerapkan cara serupa melalui pemakaian data sintetis saat menguji kinerja indeks pada prototipe basis data. Dengan membangkitkan data sendiri, jumlah baris tabel dapat diatur bertingkat sesuai skenario eksperimen.

Di PostgreSQL, jutaan baris uji dapat dibuat menggunakan satu pernyataan SQL berbasis fungsi himpunan `generate_series(awal, akhir)` (The PostgreSQL Global Development Group, 2025). Fungsi tersebut biasa digabungkan dengan `random()` untuk mengacak angka nominal dan tipe `INTERVAL` untuk menyebarkan waktu transaksi. Kode referensi unik kemudian dibentuk memakai fungsi *hash* kriptografis `md5()`.

Saat menyusun kolom tabel uji, aspek statistik yang ikut menentukan perilaku indeks adalah kardinalitas kolom, yakni derajat keunikan nilai di dalam suatu atribut (Connolly & Begg, 2015). Kolom kode referensi berkarakteristik kardinalitas tinggi karena tiap barisnya unik. Sebaliknya, kolom status transaksi hanya memuat segelintir nilai yang berulang. Penempatan indeks pada kolom berkardinalitas tinggi mendorong *Query Optimizer* memilih pembacaan indeks saat menangani kueri kesetaraan nilai eksak.
