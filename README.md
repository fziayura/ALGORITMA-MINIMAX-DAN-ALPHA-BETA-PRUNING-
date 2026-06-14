# Tic Tac Toe AI - Adversarial Search

## Deskripsi Proyek

Proyek ini merupakan implementasi algoritma Adversarial Search pada permainan Tic Tac Toe menggunakan bahasa pemrograman Python dan framework Flask.

Aplikasi memungkinkan pemain manusia (X) bermain melawan Artificial Intelligence (AI) yang menggunakan algoritma Minimax dan Alpha-Beta Pruning untuk menentukan langkah terbaik.

Selain itu, aplikasi juga menyediakan fitur pengaturan kedalaman pencarian (Depth Selector) dan menampilkan jumlah node yang dievaluasi selama proses pencarian.

---

## Fitur Utama

* Human vs AI Tic Tac Toe
* Implementasi Algoritma Minimax
* Implementasi Alpha-Beta Pruning
* Depth Selector (1–5)
* Node Evaluation Counter
* Antarmuka Web menggunakan Flask
* Reset Game
* Responsive User Interface

---

## Teknologi yang Digunakan

### Backend

* Python 3
* Flask

### Frontend

* HTML5
* CSS3
* JavaScript

### Artificial Intelligence

* Minimax Algorithm
* Alpha-Beta Pruning

---

## Struktur Project

```text
adversarial-search-faris/
│
├── app.py
├── minimax.py
├── game_tree.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── script.js
│
└── README.md
```

---

## Cara Menjalankan Program

### 1. Clone Repository

```bash
git clone https://github.com/USERNAME/adversarial-search-faris.git
```

### 2. Masuk ke Direktori Project

```bash
cd adversarial-search-faris
```

### 3. Install Dependency

```bash
pip install flask
```

### 4. Jalankan Program

```bash
python app.py
```

### 5. Buka Browser

```text
http://127.0.0.1:5000
```

---

## Cara Bermain

1. Pilih algoritma yang akan digunakan:

   * Minimax
   * Alpha-Beta Pruning

2. Pilih kedalaman pencarian (Depth).

3. Klik salah satu kotak kosong untuk melakukan langkah.

4. AI akan menghitung langkah terbaik dan memberikan respons.

5. Permainan berakhir ketika salah satu pemain menang atau terjadi seri.

---

## Pengujian

Pengujian dilakukan dengan membandingkan jumlah node yang dievaluasi oleh algoritma Minimax dan Alpha-Beta Pruning.

Hasil menunjukkan bahwa Alpha-Beta Pruning mampu mengurangi jumlah node yang dievaluasi sehingga proses pencarian menjadi lebih efisien dibandingkan Minimax standar.

---

## Konsep Artificial Intelligence yang Digunakan

### Minimax

Minimax adalah algoritma pencarian yang digunakan dalam permainan dua pemain untuk menentukan langkah terbaik dengan mengasumsikan bahwa lawan akan selalu memainkan langkah terbaiknya.

### Alpha-Beta Pruning

Alpha-Beta Pruning merupakan optimasi dari algoritma Minimax yang mengurangi jumlah node yang perlu dievaluasi tanpa mengubah hasil akhir keputusan.

---

## Pengembang

Nama    : Muhammad Faris
NIM     : 301240055
Program Studi : Teknik Informatika
Mata Kuliah : Artificial Intelligence

---

## Lisensi

Proyek ini dibuat untuk keperluan pembelajaran dan tugas akademik.
"# ALGORITMA-MINIMAX-DAN-ALPHA-BETA-PRUNING-" 
