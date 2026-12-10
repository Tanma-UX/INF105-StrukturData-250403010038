INF105-StrukturData-250403010038
Nama : Adriyan Heta Pratama 
NIM  : 250403010038
Kelas: A

1. Karena aturan penempatan insert dan urutan kunjungan sama-sama bersifat rekursif di setiap subtree, semua elemen yang lebih kecil dari sebuah simpul selalu dicatat lebih dulu, kemudian diikuti simpul itu sendiri, lalu elemen yang lebih besar.

Hasilnya: pertemuan-10/png/Hasil 1.png

2. Letak In-Order Predecessor berada pada simpul dengan nilai kunci terbesar di dalam subtree kiri (node.left) dari simpul yang akan dihapus—yaitu dengan menelusuri pointer .right secara berulang dari node.left hingga mencapai simpul paling kanan (current.right is None). Nilai In-Order Predecessor adalah nilai maksimum dari seluruh elemen di subtree kiri, sehingga nilainya lebih besar daripada semua elemen lain di subtree kiri tersebut. Di saat yang sama, nilainya tetap lebih kecil daripada nilai simpul yang dihapus (maupun seluruh elemen di subtree kanan), karena asalnya memang dari subtree kiri. Oleh karena itu, ketika kunci simpul target diganti dengan nilai In-Order Predecessor (atau In-Order Successor, yaitu nilai terkecil di subtree kanan) lalu simpul pengganti aslinya dihapus, relasi kiri < simpul < kanan tetap terpenuhi di seluruh subtree tanpa memutus rantai pointer. 

Hasilnya : pertemuan-10/png/Hasil 2.png

3. Karena biaya update (insert & delete) lebih ringan: Red-Black Tree memiliki aturan keseimbangan yang lebih longgar. Saat terjadi penyisipan atau penghapusan, Red-Black Tree membutuhkan maksimal 2 rotasi untuk insert dan maksimal 3 rotasi untuk delete, sedangkan AVL Tree bisa melakukan rotasi berantai (rebalancing naik hingga ke root) saat penghapusan. Selain itu performa rata-rata operasi campuran lebih seimbang: Pada struktur key-value umum yang sering mengalami kombinasi insert, update, delete, dan search, penghematan waktu rotasi saat modifikasi pada Red-Black Tree lebih menguntungkan dibanding sedikit keunggulan kecepatan baca pada AVL Tree.

Hasilnya: pertemuan-10/png/Hasil 3.png

4. Hasil dari pengujian unittest: pertemuan-10/png/Hasil Unittest.png