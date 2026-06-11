# 🏦 Sistem Antrian Bank

Simulasi sistem antrian bank berbasis terminal yang dibangun menggunakan Python. Program ini mengimplementasikan konsep struktur data **Queue (Antrian)** secara manual menggunakan `list` bawaan Python.

---

## 📋 Deskripsi Project

Program ini mensimulasikan sistem antrian di bank, di mana nasabah bisa mengambil nomor antrian dan teller bisa memanggil nasabah satu per satu. Seluruh interaksi dilakukan melalui menu berbasis teks (CLI).

---

## 🧠 Konsep yang Digunakan

### Queue (Antrian)
Queue adalah struktur data yang mengikuti prinsip **FIFO (First In, First Out)** — siapa yang pertama masuk, pertama keluar. Sama seperti antrian di kehidupan nyata.

| Operasi | Istilah Queue | Implementasi di Kode |
|---|---|---|
| Tambah nasabah baru | **Enqueue** | `antrean_bank.append(nama)` |
| Panggil nasabah berikutnya | **Dequeue** | `antrean_bank.pop(0)` |

### Variabel Global
```python
antrean_bank = []       # Menyimpan daftar nasabah yang sedang mengantri
riwayat_pelayanan = []  # Menyimpan nasabah yang sudah selesai dilayani
```

---

## ⚙️ Fitur

| No | Menu | Fungsi |
|---|---|---|
| 1 | Ambil Nomor Antrian | Nasabah memasukkan nama, lalu mendapat nomor antrian |
| 2 | Panggil Antrian Berikutnya | Teller memanggil nasabah pertama dalam antrian |
| 3 | Lihat Sisa Antrian | Menampilkan jumlah dan daftar nasabah yang masih mengantri |
| 4 | Lihat Riwayat Pelayanan | Menampilkan nasabah yang sudah selesai dilayani |
| 5 | Keluar | Menghentikan program |

---

## 🗂️ Struktur Kode

```
sistem_antrian_bank.py
│
├── antrean_bank[]           → List aktif nasabah yang mengantri
├── riwayat_pelayanan[]      → List nasabah yang sudah dilayani
│
├── def tambah_antrean()     → Menambahkan nasabah ke antrian (Enqueue)
├── def panggil_antrean()    → Memanggil & menghapus nasabah dari antrian (Dequeue)
│
└── while True (Main Menu)   → Loop utama yang menjalankan program
```

---

## 🔍 Penjelasan Fungsi

### `tambah_antrean(nama_nasabah)`
Menambahkan nasabah baru ke dalam antrian.

```python
def tambah_antrean(nama_nasabah):
    antrean_bank.append(nama_nasabah)       # Enqueue: tambahkan ke akhir list
    nomor_antrean = len(antrean_bank)       # Hitung posisi berdasarkan panjang list
    print(f"Halo {nama_nasabah}, anda berhasil mengambil nomor antrian: [{nomor_antrean}]")
    print(f"Silahkan tunggu, ada {nomor_antrean - 1} orang di depan anda")
```

**Cara kerjanya:**
1. `append()` menambahkan nama ke paling belakang list
2. `len()` menghitung total isi list → dipakai sebagai nomor antrian
3. `nomor_antrean - 1` = jumlah orang yang mengantri di depan nasabah tersebut

---

### `panggil_antrean()`
Memanggil nasabah pertama dalam antrian dan memindahkannya ke riwayat.

```python
def panggil_antrean():
    if not antrean_bank:
        print("Semua antrian sudah selesai dilayani, Teller bisa istirahat!")
    else:
        nasabah_panggil = antrean_bank.pop(0)   # Dequeue: hapus dari indeks 0 (terdepan)
        print(f"Nomor antrian berikutnya, silahkan menuju ke Teller: {nasabah_panggil}")
        riwayat_pelayanan.append(nasabah_panggil)  # Simpan ke riwayat
```

**Cara kerjanya:**
1. `if not antrean_bank` → mengecek apakah list kosong
2. `.pop(0)` → menghapus dan mengembalikan elemen pertama (indeks 0)
3. Nasabah yang dipanggil langsung disimpan ke `riwayat_pelayanan`

---

## 🚀 Cara Menjalankan

### Prasyarat
- Python 3.x sudah terinstall

### Langkah-langkah

1. **Clone atau download file ini**
2. **Buka terminal / VSCode**
3. **Jalankan program:**
   ```bash
   python sistem_antrian_bank.py
   ```

4. **Ikuti instruksi menu yang muncul**

---

## 💡 Contoh Penggunaan

```
=== SISTEM ANTRIAN BANK ===
1. Ambil nomor Antrean (nasabah)
2. Panggil Antrean Berikutnya (Teller)
3. Lihat Sisa Antrean saat ini
4. Lihat Riwayat nasabah selesai dilayani
5. keluar
Pilih menu (1-5): 1

Masukan nama Anda: Budi
Halo Budi, anda berhasil mengambil nomor antrian: [1]
Silahkan tunggu, ada 0 orang di depan anda

Pilih menu (1-5): 1
Masukan nama Anda: Siti
Halo Siti, anda berhasil mengambil nomor antrian: [2]
Silahkan tunggu, ada 1 orang di depan anda

Pilih menu (1-5): 2
Nomor antrian berikutnya, silahkan menuju ke Teller: Budi
```

---

## ⚠️ Catatan & Keterbatasan

- **Nomor antrian tidak permanen** — setelah nasabah dipanggil, nomor antrian tidak di-reset ulang secara otomatis. Nomor hanya mencerminkan posisi dalam list saat itu.
- **Tidak ada penyimpanan data** — semua data hilang ketika program ditutup (tidak ada database atau file).
- **Single teller** — program ini hanya mensimulasikan satu loket teller.

---

## 🔧 Kemungkinan Pengembangan

- [ ] Tambahkan nomor antrian yang lebih formal (misalnya: `A001`, `A002`)
- [ ] Simpan riwayat ke file `.txt` atau `.csv`
- [ ] Tambahkan fitur prioritas antrian (misalnya: lansia didahulukan)
- [ ] Tambahkan beberapa teller sekaligus
- [ ] Buat versi GUI menggunakan `tkinter`

---

## 👤 Author

Dibuat sebagai tugas/proyek belajar Python — implementasi struktur data Queue.
