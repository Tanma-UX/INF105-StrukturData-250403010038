INF105-StrukturData-250403010038
Nama : Adriyan Heta Pratama 
NIM  : 250403010038
Kelas: A

1. Pada graf tidak berarah (undirected), matriks memiliki pola simetri terhadap diagonal utama karena hubungan antara dua simpul berlaku dua arah. Jika simpul 0 terhubung dengan simpul 1, maka simpul 1 juga terhubung dengan simpul 0. Oleh karena itu, nilai matriks pada posisi [0][1] sama dengan [1][0].
Ketika parameter directed=True diaktifkan, hubungan hanya dicatat berdasarkan arah yang ditentukan. Misalnya, jika simpul 0 menuju simpul 1, belum tentu simpul 1 menuju simpul 0. Akibatnya, matriks tidak harus memiliki pola simetri

Hasilnya: pertemuan-11/png/Hasil-1.png

2. perintah visited.add(neighbor) harus dilakukan ketika simpul dimasukkan ke dalam antrean (enqueue) agar simpul tersebut langsung ditandai sebagai simpul yang sudah ditemukan. Hal ini penting karena dalam graf, satu simpul dapat terhubung dengan beberapa simpul lainnya. Jika penandaan baru dilakukan ketika simpul dikeluarkan dari antrean (dequeue), simpul yang sama dapat dimasukkan berkali-kali melalui hubungan yang berbeda. Akibatnya, antrean menjadi tidak efisien dan proses penelusuran dapat mengalami pengulangan yang tidak diperlukan. Dengan menandai simpul saat enqueue, setiap simpul cukup dimasukkan ke dalam antrean satu kali sehingga proses BFS lebih teratur dan terhindar dari infinite loop.

Hasilnya: pertemuan-11/png/Hasil-2.png