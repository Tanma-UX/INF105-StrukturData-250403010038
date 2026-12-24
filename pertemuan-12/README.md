INF105-StrukturData-250403010038
Nama : Adriyan Heta Pratama 
NIM  : 250403010038
Kelas: A

1. Karena Binary Heap memiliki bentuk Complete Binary Tree, yaitu setiap level terisi penuh kecuali level terakhir yang diisi secara berurutan dari kiri ke kanan. Dengan bentuk tersebut, setiap hubungan antara Parent, anak kiri, dan anak kanan dapat ditentukan menggunakan rumus indeks tanpa membutuhkan Pointer left dan right. Keuntungan menggunakan Array 1D adalah penggunaan memori lebih sederhana dan penyimpanan data lebih teratur.

Hasilnya: pertemuan-12/png/Hasil-1.png

2. Diketahui sebuah MaxHeap dengan susunan elemen:
[90, 80, 70, 30, 10, 60, 50]
Pada struktur MaxHeap, setiap parent harus memiliki nilai yang lebih besar atau sama dengan nilai child-nya. Oleh karena itu, elemen terbesar selalu berada pada posisi root (indeks 0).

a. Operasi `insert(95)` digunakan untuk menambahkan nilai 95 ke dalam MaxHeap.
Nilai 95 ditambahkan ke posisi paling akhir array.

   [90, 80, 70, 30, 10, 60, 50, 95]

Nilai 95 dibandingkan dengan parent-nya, yaitu 30. Karena 95 lebih besar, keduanya ditukar.

   [90, 80, 70, 95, 10, 60, 50, 30]

Nilai 95 kemudian dibandingkan dengan parent berikutnya, yaitu 80. Karena 95 lebih besar, keduanya kembali ditukar.

   [90, 95, 70, 80, 10, 60, 50, 30]

Selanjutnya, nilai 95 dibandingkan dengan root, yaitu 90. Karena 95 lebih besar, keduanya ditukar.

   [95, 90, 70, 80, 10, 60, 50, 30]
Setelah proses selesai, nilai 95 berada pada posisi root karena merupakan nilai terbesar.

b. Operasi `extract_max()` digunakan untuk mengambil dan menghapus elemen terbesar dari MaxHeap.
Sebelum proses dilakukan, susunan MaxHeap adalah:
[95, 90, 70, 80, 10, 60, 50, 30]

Nilai terbesar pada root, yaitu 95, diambil terlebih dahulu.
Elemen terakhir, yaitu 30, dipindahkan ke posisi root.

   [30, 90, 70, 80, 10, 60, 50]

Nilai 30 dibandingkan dengan kedua child-nya, yaitu 90 dan 70. Karena 90 merupakan nilai yang lebih besar, posisi 30 dan 90 ditukar.

   [90, 30, 70, 80, 10, 60, 50]

Nilai 30 kemudian dibandingkan dengan child berikutnya, yaitu 80 dan 10. Karena 80 lebih besar, keduanya ditukar.

   [90, 80, 70, 30, 10, 60, 50]
Proses berhenti karena susunan MaxHeap sudah memenuhi aturan bahwa parent harus lebih besar atau sama dengan child-nya, dengan demikian, nilai yang berhasil diambil melalui `extract_max()` adalah **95**.

Hasilnya: pertemuan-12/png/Hasil-2.png (Hasilnya berdasarkan data dari unittest)

3. Variabel self._counter digunakan sebagai pemecah seri ketika terdapat dua atau lebih tugas yang memiliki nilai prioritas sama. Variabel tersebut mencatat urutan masuk setiap tugas sehingga tugas yang dimasukkan lebih dahulu akan dikeluarkan lebih dahulu. Hal ini sesuai dengan prinsip FIFO (First In First Out). Jika tidak menggunakan self._counter, tugas dengan prioritas sama tidak memiliki penanda urutan masuk yang jelas. Selain itu, jika tuple hanya berisi (priority, task_name), Python akan membandingkan nama tugas ketika prioritasnya sama, sehingga urutan pelayanan bisa berdasarkan urutan alfabet, bukan urutan kedatangan. Dengan adanya self._counter, pengurutan menjadi lebih stabil dan sesuai kebutuhan penjadwalan tugas CPU.

Hasilnya: pertemuan-12/png/Hasil-3.png

4. Hasil dari pengujian unittest: pertemuan-12/png/Hasil-unittest.png