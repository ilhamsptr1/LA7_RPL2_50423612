# LA7_RPL2_50423612

Repository ini dibuat untuk memenuhi tugas Laporan Akhir (LA) Pertemuan 7 Praktikum Rekayasa Perangkat Lunak 2 mengenai Version Control System, Git, dan GitHub.

## Identitas Praktikan
- **Nama** : Ilham Saputra
- **NPM** : 50423612
- **Kelas** : 4IA14
- **Mata Praktikum** : Rekayasa Perangkat Lunak 2

## Penjelasan File Activity (`bfs_dfs.py`)
File `bfs_dfs.py` adalah program sederhana berbahasa Python yang mengimplementasikan dua algoritma penelusuran graf (*graph traversal*), yaitu:

1. **Breadth-First Search (BFS)** (`bfs(graph, start)`): Menelusuri graf secara melebar dari simpul awal ke seluruh simpul tetangga per level menggunakan struktur data antrean (`collections.deque`).
2. **Depth-First Search (DFS)** (`dfs(graph, start)`): Menelusuri graf secara mendalam mengikuti satu cabang hingga ujung sebelum kembali (*backtrack*) menggunakan struktur data tumpukan (*stack*) secara iteratif.

Pada fungsi `main()`, pengguna memasukkan jumlah simpul, jumlah *edge*, pasangan simpul yang terhubung, serta simpul awal. Program kemudian menampilkan *Adjacency List* graf beserta urutan hasil penelusuran BFS dan DFS.

## Cara Menjalankan Program
Pastikan Python 3 sudah terpasang, lalu jalankan perintah berikut pada terminal:

```bash
python bfs_dfs.py
```
