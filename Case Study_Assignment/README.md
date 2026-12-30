INF105-StrukturData-250403010038
Nama : Adriyan Heta Pratama 
NIM  : 250403010038
Kelas: A

1. Dengan indeks 0-based dan i = 4:
- Parent = (i - 1) // 2 = (4 - 1) // 2 = 3 // 2 = 1
- Left Child = 2 * i + 1 = 2 * 4 + 1 = 9
- Right Child = 2 * i + 2 = 2 * 4 + 2 = 10
Jadi, Parent Fajar berada pada indeks 1, Left Child pada indeks 9, dan Right Child pada indeks 10.

Pada heap enam elemen, indeks yang tersedia hanya 0 sampai 5. Artinya, indeks 9 dan 10 belum terisi sehingga Fajar tidak mempunyai anak. Perlu diperhatikan bahwa soal ini menanyakan kondisi hipotetis Fajar di indeks 4; pada hasil tracing enam pasien di atas, Fajar sebenarnya berada di indeks 2.


2. Root pada Min-Heap adalah elemen dengan prioritas paling tinggi. Ketika root dihapus, posisi root harus tetap terisi agar bentuk heap tetap berupa complete binary tree. Karena itu, elemen paling akhir dipindahkan ke indeks 0. Elemen terakhir merupakan simpul paling kanan pada tingkat terbawah. Menghapusnya tidak merusak bentuk complete binary tree. Setelah dipindahkan, Heapify Down mengembalikan aturan prioritas heap dengan menukar elemen tersebut ke bawah selama masih lebih besar prioritasnya daripada anak yang tepat.

Jika indeks 0 langsung dihapus lalu semua elemen digeser ke kiri:
- Banyak elemen harus dipindahkan atau digeser.
- Bentuk dan hubungan parent-anak berubah sehingga heap perlu diperiksa kembali.
- Proses penghapusan menjadi O(n) karena pergeseran dapat melibatkan hampir seluruh elemen.
Dengan memindahkan elemen terakhir ke root, lalu melakukan Heapify Down, operasi extract_min() cukup memerlukan O(log n) pada heap biner karena tinggi heap bertambah secara logaritmik terhadap jumlah elemen. Mengakses root sendiri adalah O(1).


HASIL SIMULASI ANTREAN TRIAGE IGD

Urutan pasien yang dilayani:
1. Citra - Serangan Jantung (Level 1, kedatangan ke-3)
2. Fajar - Sesak Napas Berat (Level 1, kedatangan ke-6)

Alasan:
Keduanya memiliki prioritas Level 1. Citra dilayani lebih dahulu karena datang
sebelum Fajar (aturan tie-breaker urutan kedatangan).

Sisa antrean:
- Deni - Patah Tulang (Level 2)
- Andi - Demam Tinggi (Level 3)
- Eka - Luka Ringan (Level 4)
- Budi - Flu Ringan (Level 5)

Catatan:
Urutan internal array heap bukan selalu urutan keseluruhan antrean yang sudah
terurut. Heap hanya menjamin elemen dengan prioritas tertinggi berada di root.

Hasil Simulasi: Case Study_Assignment/png/Hasil.png

