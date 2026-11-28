# TUGAS 1: KUMPULAN JURNAL ILMIAH PENDUKUNG

**Nama Peneliti (Mahasiswa):** Naufal Ali Hilmi  
**Metode Penelitian:** Kuantitatif Eksperimental  
**Judul Penulisan Ilmiah:** Analisis Komparasi Kinerja Indeks B-Tree dan Hash Index terhadap Waktu Eksekusi Kueri pada Tabel Transaksional PostgreSQL dengan Skema Data Sintetis  

---

## JURNAL 1
* **Judul Artikel:** Analisis Penerapan Indexing dan Query Optimization pada Database MySQL untuk Meningkatkan Performa Aplikasi Absensi Mahasiswa Universitas Pamulang  
* **Nama Peneliti:** Muhammad Naufal Skha Yusfa, Ahyat Musyawwa, dan Aldy Bifal Pratama  
* **Tahun Penelitian:** 2025  
* **Informasi Publikasi:** *Journal of Information Systems and Business Technology* (JISBT), Vol. 1, No. 4, Desember 2025, hlm. 9–14. E-ISSN: 3109-8886. URL: https://journal.jci.co.id/jisbt  

### Kutipan Langsung:
Yusfa dkk. (2025) menyatakan:
> "Dalam implementasinya, metode manual masih lebih sering digunakan karena kondisi jaringan yang tidak stabil, sehingga proses absensi dapat memakan waktu 10–15 menit pada awal perkuliahan. Penelitian ini menganalisis penerapan indexing dan optimasi query pada database MySQL guna meningkatkan kinerja aplikasi absensi berbasis web, sehingga sistem online dapat berjalan lebih cepat dan efisien. Metode penelitian mencakup analisis situasi mitra yang melibatkan dosen serta mahasiswa Program Studi Sistem Informasi, diikuti uji coba menggunakan 30 data dummy mahasiswa. Teknik optimasi seperti pembuatan indeks pada kolom NIM dan tanggal serta analisis query menggunakan EXPLAIN diterapkan pada prototipe berbasis PHP. Hasil penelitian menghasilkan prototipe absensi PHP-MySQL yang lebih responsif beserta panduan penggunaan bagi dosen. Upaya ini diharapkan mampu mengurangi ketergantungan pada presensi manual dan mendukung transformasi digital di lingkungan pendidikan tinggi melalui penguatan performa basis data dan keandalan sistem."

### Kutipan Tidak Langsung:
Absensi awal perkuliahan di Universitas Pamulang masih sering dilakukan manual dan memakan waktu 10 hingga 15 menit akibat jaringan yang kurang stabil serta belum adanya indeks basis data. Yusfa dkk. (2025) kemudian menambahkan indeks pada kolom NIM dan tanggal serta memeriksa rencana kueri melalui `EXPLAIN` pada prototipe PHP-MySQL. Hasilnya, waktu pemrosesan berkurang dan sistem presensi daring menjadi lebih responsif bagi dosen maupun mahasiswa.

---

## JURNAL 2
* **Judul Artikel:** Evaluasi Kinerja Sistem Basis Data Relasional pada Aplikasi E-Commerce Menggunakan Algoritma Indexing  
* **Nama Peneliti:** Supriadi Panggabean dan Euis Siti Nur Azizah  
* **Tahun Penelitian:** 2025  
* **Informasi Publikasi:** *Jurnal Pustaka Data*, Vol. 5, No. 1, Juni 2025, hlm. 70–76. DOI: https://doi.org/10.55382/jurnalpustakadata.v5i1.998  

### Kutipan Langsung:
Panggabean dan Azizah (2025) menyatakan:
> "Penerapan teknik indexing pada kolom-kolom tertentu dalam database, seperti product_id, customer_id, dan transaction_date, diharapkan dapat mempercepat waktu eksekusi query dan mengoptimalkan penggunaan sumber daya. Penelitian ini menggunakan pendekatan kuantitatif eksperimental dengan dataset e-commerce yang mencakup transaksi, produk, dan informasi pelanggan. Hasil penelitian menunjukkan bahwa penerapan indexing secara signifikan mengurangi waktu eksekusi query dan menurunkan penggunaan CPU serta memori selama eksekusi query dibandingkan dengan kondisi tanpa indexing. Meskipun demikian, penerapan indexing juga mempengaruhi kinerja pada operasi penyisipan dan pembaruan data. Oleh karena itu, pemilihan kolom yang tepat untuk diindeks sangat penting untuk mencapai keseimbangan antara kinerja baca dan tulis dalam sistem basis data relasional pada aplikasi e-commerce. Penelitian ini memberikan wawasan tentang pengaruh teknik indexing terhadap kinerja sistem basis data dan dapat menjadi acuan bagi pengembang aplikasi e-commerce untuk meningkatkan efisiensi sistem basis data mereka."

### Kutipan Tidak Langsung:
Panggabean dan Azizah (2025) menguji pemasangan indeks pada kolom ID produk, ID pelanggan, dan tanggal transaksi menggunakan dataset aplikasi *e-commerce*. Waktu eksekusi kueri langsung turun disertai penghematan CPU dan memori. Sebaliknya, operasi penyisipan (*insert*) dan pembaruan (*update*) berjalan lebih lambat sebagai timbal balik (*trade-off*), sehingga penentuan kolom indeks harus disesuaikan dengan porsi beban baca terhadap tulis.

---

## JURNAL 3
* **Judul Artikel:** Optimisasi Performa Akses Data dalam Grafana Menggunakan Indeks B-Tree MySQL  
* **Nama Peneliti:** Muhammad Samsul Anwar dan Nanang Fakhrur Rozi  
* **Tahun Penelitian:** 2024  
* **Informasi Publikasi:** *Prosiding Seminar Implementasi Teknologi Informasi dan Komunikasi* (SEMTIK), Vol. 3, No. 2, Juli 2024, hlm. 286–292. ISSN: 2809-9834. DOI: https://doi.org/10.31284/p.semtik.2024-2.6211  

### Kutipan Langsung:
Anwar dan Rozi (2024) menyatakan:
> "Performa Grafana sangat tergantung pada efisiensi akses data, yang sering kali menjadi tantangan utama ketika menggunakan MySQL untuk basis data yang besar. Salah satu teknik untuk meningkatkan performa akses data adalah pengindeksan, di mana indeks B-Tree menjadi salah satu yang paling umum digunakan dalam MySQL karena efisiensinya dalam pencarian dan pengurutan data. Penelitian ini bertujuan untuk mengevaluasi dampak pengindeksan B-Tree terhadap performa akses data di MySQL yang digunakan dalam Grafana. Pengujian dilakukan dengan membandingkan waktu eksekusi query antara tabel yang diindeks dan tidak diindeks. Hasil pengujian menunjukkan bahwa penggunaan indeks B-Tree secara signifikan mengurangi waktu total query, sementara mempertahankan efisiensi penyimpanan data. Temuan ini menegaskan pentingnya pengindeksan dalam meningkatkan kinerja sistem basis data, khususnya dalam konteks aplikasi real-time seperti Grafana. Studi ini merekomendasikan penelitian lebih lanjut untuk mengembangkan teknik pengindeksan yang lebih canggih guna mengatasi tantangan performa saat data semakin besar. Dengan demikian, penelitian ini memberikan kontribusi untuk pemahaman lebih lanjut dalam optimalisasi kinerja basis data dalam konteks monitoring dan analisis real-time."

### Kutipan Tidak Langsung:
Tampilan dasbor Grafana sangat bergantung pada kecepatan baca MySQL. Melalui pengujian perbandingan terhadap tabel tanpa indeks, Anwar dan Rozi (2024) mendapati bahwa indeks B-Tree mempercepat total waktu eksekusi kueri sekaligus menjaga pemakaian ruang penyimpanan tetap efisien.

---

## JURNAL 4
* **Judul Artikel:** Pengembangan Sistem E-Commerce Berbasis Web dengan Optimalisasi Database untuk Penjualan Produk UMKM  
* **Nama Peneliti:** Dinnar Rizky dan Fiqih Zulfikar  
* **Tahun Penelitian:** 2025  
* **Informasi Publikasi:** *Journal of Information Systems and Business Technology* (JISBT), Vol. 1, No. 4, Desember 2025, hlm. 50–53. E-ISSN: 3109-8886. URL: https://journal.jci.co.id/jisbt  

### Kutipan Langsung:
Rizky dan Zulfikar (2025) menyatakan:
> "Performa sistem sering terganggu karena desain database yang tidak optimal. Penelitian ini bertujuan untuk membuat sistem e-commerce berbasis web dengan menerapkan teknik optimalisasi database agar proses transaksi dan pengelolaan data menjadi lebih efisien. Pada pengembangan sistem ini digunakan metode Waterfall, yaitu mencakup analisis kebutuhan, perancangan, implementasi, dan pengujian. Proses optimalisasi database dilakukan dengan cara membuat indexing, memperbaiki struktur query, serta melakukan normalisasi tabel berdasarkan hasil penelitian sebelumnya terkait optimasi database pada MySQL dan DBMS lainnya. Hasil pengujian menunjukkan bahwa penerapan indexing dan optimasi query dapat mengurangi waktu eksekusi saat mencari produk dan melakukan transaksi secara signifikan dibandingkan dengan desain awal. Sistem e-commerce yang berhasil dibuat mampu mendukung proses penjualan UMKM dengan lebih cepat, terstruktur, dan efisien. Dengan demikian, penelitian ini memberikan kontribusi berupa implementasi sistem yang tidak hanya fokus pada fungsi e-commerce, tetapi juga meningkatkan kinerja database sebagai bagian penting dalam transformasi digital UMKM."

### Kutipan Tidak Langsung:
Rancangan basis data yang belum optimal sering memperlambat aplikasi *e-commerce* penjualan produk UMKM. Pada pengembangan sistem berpola Waterfall, Rizky dan Zulfikar (2025) menerapkan pembuatan indeks, penataan ulang kueri, serta normalisasi tabel berdasarkan kajian terdahulu. Pencarian produk dan transaksi pun berlangsung lebih cepat.

---

## JURNAL 5
* **Judul Artikel:** Analisis Pengaruh Implementasi Index B-Tree terhadap Kinerja Waktu Database  
* **Nama Peneliti:** Dita Ayu Eka Saputri, Nimas Adjeng Nutfa Rabbaani, Putri Dia Lestari, dan Siti Mukaromah  
* **Tahun Penelitian:** 2023  
* **Informasi Publikasi:** *Prosiding Seminar Nasional Teknologi dan Sistem Informasi* (SITASI) 2023, Surabaya, 6–7 September 2023, hlm. 475–481. ISSN: 2828-786X  

### Kutipan Langsung:
Saputri dkk. (2023) menyatakan:
> "Index B-Tree adalah struktur data yang digunakan dalam sistem basis data. Pengimplementasiannya untuk meningkatkan kinerja pencarian dan pengurutan data. Dilakukannya penelitian ini bertujuan untuk menganalisis pengaruh penggunaan index dengan konsep B-Tree terhadap kinerja waktu database. Salah satu teknik yang dapat digunakan adalah dengan mengimplementasikan index B-Tree dalam basis data. Maka dari itu, metode penelitian yang digunakan adalah metode eksperimental. Pengujian serangkaian query yang mencakup operasi pencarian dan pengurutan data dieksekusi dengan dan tanpa implementasi index B-Tree. Waktu eksekusi query akan diukur dan dibandingkan antara kedua kasus tersebut. Dari pengujian, diharapkan dapat menunjukkan hasil bahwa index B-Tree memiliki pengaruh signifikan terhadap kinerja waktu database. Selain itu, penelitian ini juga dapat memberikan wawasan yang berguna untuk mencapai kinerja waktu yang optimal."

### Kutipan Tidak Langsung:
Saputri dkk. (2023) menguji indeks B-Tree menggunakan metode eksperimental. Pengukuran pada serangkaian kueri pencarian serta pengurutan data menunjukkan bahwa tabel berindeks B-Tree dieksekusi jauh lebih cepat dibandingkan kondisi tanpa indeks.
