# Praktikum 10: Implementasi BST Kustom & Simulasi Rotasi AVL

## Identitas Mahasiswa
- **Nama:** [yohanes  alfianus rajing]
- **NIM:** [250403010045]
- **Kelas:** [kelas B ]

## Tangkapan Layar Eksekusi
- *(![alt text](image.png)`python praktikum_10.py` di sini)*
- *(![alt text](image-1.png) `python -m unittest test_praktikum_10.py` di sini)*

## Jawaban Pertanyaan Analisis

### 1. Mengapa `inorder_traversal()` pada BST selalu menghasilkan urutan ascending terlepas dari urutan penyisipan?
Pada setiap simpul `N` di dalam Binary Search Tree (BST), berlaku invarian struktural bahwa seluruh kunci pada *left subtree* lebih kecil daripada kunci `N`, dan seluruh kunci pada *right subtree* lebih besar daripada kunci `N`. Penelusuran *In-Order* mengikuti urutan **Left → Node → Right (L-N-R)** secara rekursif. Karena seluruh nilai yang lebih kecil dikunjungi lebih dulu di sisi kiri, kemudian nilai simpul saat ini, dan terakhir nilai yang lebih besar di sisi kanan, urutan keluarannya selalu terurut menaik (*ascending*) selama aturan BST dipertahankan saat penyisipan.

### 2. Di manakah letak In-Order Predecessor dan mengapa penggantian dengannya tetap menjaga validitas BST?
*In-Order Predecessor* dari suatu simpul adalah simpul dengan **nilai kunci terbesar di dalam *left subtree***-nya (dapat ditemukan dengan melangkah ke `node.left` lalu terus bergerak ke `.right` hingga `None`). Nilai ini lebih besar daripada seluruh elemen lain di *left subtree* dan lebih kecil daripada seluruh elemen di *right subtree* (serta lebih kecil daripada nilai simpul yang dihapus). Oleh karena itu, ketika nilai simpul yang dihapus diganti dengan *In-Order Predecessor* lalu simpul *predecessor* tersebut dihapus, relasi `left < node < right` di seluruh pohon tetap terjaga.

### 3. Mengapa `std::map` (C++) dan `TreeMap` (Java) lebih memilih Red-Black Tree dibanding AVL Tree?
AVL Tree menjaga keseimbangan secara ketat (selisih tinggi *left* dan *right subtree* maksimal `1`), sehingga tinggi pohon lebih kecil dan operasi *lookup* (`search`) rata-rata sedikit lebih cepat. Namun, keseimbangan yang terlalu ketat membuat penyisipan dan penghapusan berisiko memicu rotasi lebih sering. **Red-Black Tree** memiliki aturan keseimbangan yang lebih longgar (tinggi maksimal sekitar `2 log₂(n + 1)`), sehingga membutuhkan **lebih sedikit rotasi saat `insert` dan `delete`**. Untuk struktur penyimpanan *key-value* umum yang sering mengalami perubahan data (insert/delete) dan bukan hanya baca/cari, Red-Black Tree memberikan performa keseluruhan yang lebih seimbang dan konsisten.