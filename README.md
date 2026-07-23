# Optical Character Recognition (OCR) Indonesian License Plate using Visual Language Model (VLM)

## Deskripsi

Project ini merupakan implementasi Optical Character Recognition (OCR) pada plat nomor kendaraan Indonesia menggunakan **Visual Language Model (VLM)** yang dijalankan melalui **LM Studio** dan diintegrasikan dengan **Python**.

Model VLM menerima input berupa gambar plat nomor kendaraan, kemudian menghasilkan prediksi nomor plat. Hasil prediksi dibandingkan dengan ground truth menggunakan metrik **Character Error Rate (CER)**.

---

## Dataset

Dataset yang digunakan:

**Indonesian License Plate Recognition Dataset**

https://www.kaggle.com/datasets/juanthomaswijaya/indonesian-license-plate-dataset

Dataset yang digunakan pada project ini:

```
dataset/
│
├── classes.names
│
├── images/
│   └── test/
│
└── labels/
    └── test/
```

---

## Tools

- Python 3.13
- LM Studio
- Visual Language Model (Qwen2.5-VL)
- VS Code

---

## Library

Install seluruh library menggunakan:

```bash
pip install openai
pip install pandas
pip install tqdm
pip install python-Levenshtein
```

atau

```bash
pip install -r requirements.txt
```

---

## Struktur Project

```
Project
│
├── dataset
│   ├── classes.names
│   ├── images
│   │   └── test
│   └── labels
│       └── test
│
├── main.py
├── cer.py
├── results.csv
├── requirements.txt
└── README.md
```

---

## Menjalankan LM Studio

1. Install LM Studio.
2. Download model Visual Language Model (VLM), misalnya:

```
Qwen2.5-VL-3B-Instruct
```

atau

```
Qwen2.5-VL-7B-Instruct
```

3. Load model.
4. Aktifkan API Server.

```
http://localhost:1234
```

Pastikan server berjalan sebelum menjalankan program Python.

---

## Menjalankan Program

Jalankan program dengan perintah:

```bash
python main.py
```

Program akan:

- Membaca seluruh gambar pada folder `dataset/images/test`
- Mengirim gambar ke LM Studio
- Meminta model mengenali nomor plat
- Membaca ground truth dari folder `labels/test`
- Menghitung Character Error Rate (CER)
- Menyimpan hasil ke `results.csv`

---

## Prompt

Prompt yang digunakan:

```
What is the license plate number shown in this image?

Respond only with the plate number.
```

---

## Character Error Rate (CER)

CER digunakan untuk mengukur tingkat kesalahan hasil OCR.

Rumus:

```
CER = (S + D + I) / N
```

Keterangan:

- S = Substitution
- D = Deletion
- I = Insertion
- N = Jumlah karakter ground truth

Pada project ini perhitungan CER dilakukan menggunakan algoritma Levenshtein Distance melalui library `python-Levenshtein`.

---

## Output

Program menghasilkan file:

```
results.csv
```

Format:

| image | ground_truth | prediction | CER_score |
|------|------|------|------|

Contoh:

| image | ground_truth | prediction | CER_score |
|------|------|------|------|
| test001_1.jpg | B1408BCD | B1408BCD | 0.0000 |
| test001_2.jpg | BP1408BCD | B140BCD | 0.1111 |

---

## Cara Kerja Sistem

```
Dataset Image
      │
      ▼
Python
      │
      ▼
LM Studio API
      │
      ▼
Visual Language Model
      │
      ▼
Prediksi Plat Nomor
      │
      ▼
Perhitungan CER
      │
      ▼
results.csv
```

---

## Repository

Source code dibuat untuk memenuhi tugas Asesmen Akhir Semester mata kuliah **Computer Vision (RE604)** Program Studi Teknik Robotika.

---

## Author

Nama : Ardianivo Quaresma

Program Studi : Teknik Robotika

Politeknik Negeri Batam