# DiaPredict - Diabetes Risk Classifier Comparison

DiaPredict adalah aplikasi web berbasis Flask yang digunakan untuk mendeteksi risiko diabetes pada pasien menggunakan model Machine Learning. Aplikasi ini membandingkan hasil klasifikasi dari dua algoritma populer secara berdampingan (*side-by-side*), yaitu **Decision Tree** dan **Support Vector Machine (SVM)**, yang dilatih menggunakan *Pima Indians Diabetes Dataset*.

Aplikasi ini dirancang dengan antarmuka web modern (*glassmorphism style*), responsif, dilengkapi validasi input yang dinamis, serta memberikan saran kesehatan sesuai dengan hasil prediksi masing-masing model.

---

## 🚀 Fitur Utama

1. **Dual-Model Classifier Comparison**: Membandingkan langsung hasil diagnosis risiko diabetes dari algoritma *Decision Tree* dan *SVM*.
2. **Glassmorphism UI**: Desain antarmuka gelap (*dark mode*) yang estetis dengan efek blur kaca, gradasi warna vibran, dan mikro-animasi interaktif.
3. **Validasi Input Cerdas**: Validasi rentang nilai klinis secara dinamis langsung pada formulir masukan sebelum data diproses oleh model.
4. **Dynamic Medical Advice**: Memberikan anjuran medis/rekomendasi gaya hidup sehat secara otomatis berdasarkan status prediksi model.
5. **Responsif**: Tampilan antarmuka yang optimal saat diakses melalui perangkat seluler (*mobile*) maupun komputer (*desktop*).

---

## 📁 Struktur Direktori Proyek

```text
flask_baim/
├── .venv/                 # Virtual environment Python
├── static/
│   └── style.css          # Desain dan animasi glassmorphic
├── templates/
│   └── index.html         # Struktur halaman web & logika form (Fetch API)
├── .gitignore             # Daftar berkas yang diabaikan oleh Git
├── app.py                 # File utama aplikasi Flask & backend prediksi
├── model.pkl              # File model tersimpan (Decision Tree & SVM)
├── scaler.pkl             # File normalisasi scaler (StandardScaler)
└── README.md              # Dokumentasi proyek
```

---

## 🛠️ Persyaratan Sistem

Pastikan Anda telah memasang pustaka-pustaka berikut pada environment Anda:
* **Python** (Versi 3.9 ke atas sangat disarankan)
* **Flask**
* **scikit-learn**
* **numpy**
* **pandas**
* **scipy**

---

## 📥 Panduan Instalasi & Penggunaan

Ikuti langkah-langkah di bawah ini untuk menjalankan proyek di komputer lokal Anda:

### 1. Masuk ke Direktori Proyek
Buka terminal atau CMD, lalu arahkan ke folder proyek ini:
```bash
cd "d:/college/TI-2C/sem 4/Cloud/jobsheet_pyhton/flask_baim"
```

### 2. Aktifkan Virtual Environment (`.venv`)
* **Menggunakan PowerShell (Windows):**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
  *(Jika terjadi kendala izin akses kebijakan eksekusi, ketik `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process` terlebih dahulu)*
  
* **Menggunakan Command Prompt (CMD):**
  ```cmd
  .\.venv\Scripts\activate.bat
  ```

* **Menggunakan Bash/Linux/macOS:**
  ```bash
  source .venv/bin/activate
  ```

Setelah aktif, tanda `(.venv)` akan muncul di awal baris terminal Anda.

### 3. Instal Dependensi
Pasang semua dependensi library Python yang diperlukan:
```bash
pip install flask pandas scikit-learn numpy scipy
```

### 4. Jalankan Aplikasi
Jalankan aplikasi utama Flask:
```bash
python app.py
```

### 5. Akses Aplikasi di Browser
Buka browser Anda dan navigasikan ke URL berikut:
```text
http://127.0.0.1:5000
```

---

## 📊 Dataset & Parameter Masukan

Prediksi risiko diabetes didasarkan pada 8 parameter kesehatan klinis dari **Pima Indians Diabetes Dataset**:

| Parameter | Nama Indonesia | Batasan Valid | Nilai Default |
| :--- | :--- | :--- | :--- |
| `Pregnancies` | Kehamilan | 0 - 20 kali | 2 |
| `Glucose` | Glukosa Darah | 0 - 300 mg/dL | 120 |
| `BloodPressure` | Tekanan Darah Diastolik | 0 - 200 mmHg | 70 |
| `SkinThickness` | Ketebalan Lipatan Kulit | 0 - 100 mm | 20 |
| `Insulin` | Kadar Insulin Serum 2 Jam | 0 - 1000 μU/mL | 80 |
| `BMI` | Indeks Massa Tubuh | 0.0 - 80.0 kg/m² | 25.0 |
| `DiabetesPedigreeFunction` | Riwayat Keturunan Diabetes | 0.0 - 3.0 | 0.47 |
| `Age` | Umur | 1 - 120 tahun | 33 |

---

> **⚠️ Catatan Penting:** Aplikasi ini dibuat untuk kepentingan edukasi/tugas kuliah komputasi awan. Prediksi yang dihasilkan oleh model machine learning ini bukanlah diagnosis medis resmi. Konsultasikan selalu kondisi kesehatan Anda dengan dokter ahli.
