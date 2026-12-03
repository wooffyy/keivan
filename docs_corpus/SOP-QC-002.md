---
SOP-QC-002
Klasifikasi Tingkat Keparahan Cacat
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini menetapkan tata cara pengelompokan tingkat keparahan cacat papan kosong (bare board) di PT Karya Daya Mikroelektronika (KDM) ke dalam kategori Kritis, Mayor, dan Minor, serta mengatur tindak lanjut pencatatan dan disposisinya.

## 2. Ruang Lingkup

Prosedur ini berlaku untuk enam jenis cacat resmi KDM, yaitu missing_hole, mouse_bite, open_circuit, short, spur, dan spurious_copper, baik yang ditemukan melalui AOI (Automated Optical Inspection, inspeksi optik otomatis) maupun verifikasi manual. Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Teknisi Rework, dan Manajer QC.

Kelainan fisik papan di luar enam jenis cacat tersebut ditangani melalui pencatatan ketidaksesuaian pada FRM-QC-04 (NCR) untuk dikaji oleh Supervisor QC dan Manajer QC berdasarkan dampak fungsional papan.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| Tingkat keparahan | Pengelompokan bobot dampak cacat papan kosong menjadi Kritis, Mayor, atau Minor. |
| Kritis | Kelompok cacat yang mengakibatkan kegagalan fungsi kelistrikan atau perakitan komponen secara langsung. |
| Mayor | Kelompok cacat yang berpotensi tinggi menimbulkan gangguan isolasi atau kegagalan rangkaian apabila tidak ditangani. |
| Minor | Kelompok cacat ringan pada tepi jalur atau papan yang tidak langsung memutus fungsi rangkaian selama masih dalam batas toleransi. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot, dikalikan 100%. |
| Verifikasi manual | Pemeriksaan visual oleh Inspektur QC terhadap papan kandidat cacat maupun sampel papan yang lolos AOI. |
| Hold | Status lot yang ditahan sementara dan dilarang berpindah ke proses produksi berikutnya. |
| Konsesi | Persetujuan tertulis Manajer QC untuk merilis lot atau papan yang tidak memenuhi kriteria standar. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |

Definisi operasional enam jenis cacat KDM:

| Jenis Cacat | Definisi Operasional |
|---|---|
| missing_hole | Lubang yang seharusnya terbentuk sesuai rancangan tidak ada pada papan. |
| mouse_bite | Cekungan tidak beraturan pada tepi jalur konduktor atau tepi papan. |
| open_circuit | Jalur konduktor terputus sehingga bagian yang seharusnya tersambung menjadi terpisah. |
| short | Dua jalur atau konduktor yang seharusnya terpisah saling terhubung. |
| spur | Tonjolan tembaga kecil yang menonjol keluar dari tepi jalur konduktor. |
| spurious_copper | Sisa tembaga yang berdiri sendiri di area papan yang seharusnya kosong. |

## 4. Tanggung Jawab

| Jabatan | Tanggung jawab |
|---|---|
| Operator AOI | Menentukan tingkat keparahan cacat nyata hasil pemindaian AOI dan mencatatnya pada FRM-QC-01. |
| Inspektur QC | Menentukan tingkat keparahan cacat hasil verifikasi manual dan mencatatnya pada FRM-QC-01. |
| Supervisor QC | Menerima laporan lot hold, mencantumkan jenis cacat dan tingkat keparahan pada FRM-QC-04 (NCR), menetapkan disposisi rework atau scrap, serta mengeskalasikan lot. |
| Teknisi Rework | Menerima FRM-QC-03 dan melaksanakan pengerjaan ulang sesuai tingkat keparahan dan instruksi kerja. |
| Manajer QC | Menerima eskalasi lot dengan tingkat cacat berlebih dan menyetujui atau menolak rilis dengan konsesi. |

## 5. Prosedur

### 5.1 Penentuan Tingkat Keparahan

1. Operator AOI membaca daftar jenis cacat nyata yang telah dipastikan pada hasil pemindaian AOI.
2. Operator AOI mencocokkan setiap jenis cacat dengan tabel klasifikasi pada Bagian 6.
3. Operator AOI menulis tingkat keparahan (Kritis, Mayor, atau Minor) di samping setiap jenis cacat pada FRM-QC-01 Laporan Inspeksi Lot.
4. Inspektur QC mengulangi langkah 2 dan 3 untuk setiap cacat yang ditemukan saat verifikasi manual pada FRM-QC-01.
5. Operator AOI atau Inspektur QC mencatat seluruh jenis cacat apabila satu papan memiliki lebih dari satu cacat, menetapkan tingkat keparahan papan berdasarkan cacat yang paling parah (urutan prioritas: Kritis, Mayor, lalu Minor), dan menghitung papan tersebut sebagai satu unit papan cacat.
6. Inspektur QC memisahkan papan dan melaporkannya kepada Supervisor QC untuk dicatat pada FRM-QC-04 (NCR) apabila ditemukan kelainan fisik di luar enam jenis cacat resmi KDM.

### 5.2 Tindak Lanjut Berdasarkan Tingkat Keparahan

7. Operator AOI menghitung tingkat cacat lot menggunakan rumus pada Bagian 6 dan mencatatnya pada FRM-QC-01.
8. Operator AOI menahan (hold) lot apabila total tingkat cacat lot melebihi 2%.
9. Operator AOI mengisi FRM-QC-02 Tag Karantina dan menempelkannya pada lot hold.
10. Operator AOI melaporkan lot hold beserta rincian tingkat keparahan cacat kepada Supervisor QC.
11. Supervisor QC mengeskalasikan lot kepada Manajer QC apabila tingkat cacat lot melebihi 5%.
12. Supervisor QC mencantumkan seluruh jenis cacat beserta tingkat keparahannya pada FRM-QC-04 (NCR).
13. Supervisor QC dan Manajer QC menetapkan pilihan disposisi lot (rework, scrap, atau rilis dengan konsesi) dengan mempertimbangkan tingkat keparahan cacat sesuai ketentuan pada Bagian 6 dan SOP-QC-011.
14. Supervisor QC mengisi FRM-QC-03 Permintaan Rework apabila disposisi yang ditetapkan adalah rework.
15. Teknisi Rework melaksanakan pengerjaan ulang sesuai FRM-QC-03 dan WI-RWK-01.

## 6. Kriteria dan Ambang

**Klasifikasi tingkat keparahan cacat:**

| Tingkat Keparahan | Jenis Cacat |
|---|---|
| Kritis | open_circuit, short, missing_hole |
| Mayor | spurious_copper |
| Minor | mouse_bite, spur |

**Rumus tingkat cacat lot** (mengacu pada praktik umum industri):

**Tingkat cacat (%) = (Jumlah papan cacat ÷ Jumlah papan yang diinspeksi) × 100%**

Setiap papan bercacat nyata tetap dihitung sebagai satu papan cacat dalam perhitungan tingkat cacat lot tanpa membedakan tingkat keparahannya.

**Ambang batas lot dan ketentuan per tingkat keparahan:**

| Kondisi / Kategori | Ketentuan dan Tindakan Wajib |
|---|---|
| Tingkat cacat lot > 2% (akumulatif semua tingkat) | Lot ditahan (hold), pasang FRM-QC-02, dan terbitkan FRM-QC-04 |
| Tingkat cacat lot > 5% (akumulatif semua tingkat) | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |
| Cacat tingkat Kritis | Unit cacat wajib ditetapkan scrap, kecuali spesifikasi kontrak pelanggan mengizinkan rework terbatas atau pelanggan menyetujui konsesi tertulis |
| Cacat tingkat Mayor | Diprioritaskan untuk disposisi rework (pembersihan tembaga sisa) atau rilis dengan konsesi apabila jarak isolasi masih memenuhi batas kriteria |
| Cacat tingkat Minor | Dapat ditetapkan untuk rework (penghalusan tepi jalur/papan) atau rilis dengan konsesi oleh Manajer QC apabila lebar jalur dan jarak isolasi memenuhi WI-QC-01 |

**Contoh penerapan pencatatan pada FRM-QC-01:**

| Contoh Kasus | Tingkat Keparahan | Tindakan Pencatatan |
|---|---|---|
| Papan B-000123 memiliki open_circuit | Kritis | Tulis "Kritis" di samping jenis cacat pada FRM-QC-01 |
| Papan B-000123 memiliki short | Kritis | Tulis "Kritis" di samping jenis cacat pada FRM-QC-01 |
| Papan B-000123 memiliki missing_hole | Kritis | Tulis "Kritis" di samping jenis cacat pada FRM-QC-01 |
| Papan B-000123 memiliki spurious_copper | Mayor | Tulis "Mayor" di samping jenis cacat pada FRM-QC-01 |
| Papan B-000123 memiliki mouse_bite | Minor | Tulis "Minor" di samping jenis cacat pada FRM-QC-01 |
| Papan B-000123 memiliki spur | Minor | Tulis "Minor" di samping jenis cacat pada FRM-QC-01 |
| Papan B-000123 memiliki short dan spur sekaligus | Kritis | Catat kedua cacat, tetapkan status papan "Kritis", hitung sebagai 1 papan cacat |

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-011 Disposisi Rework, Scrap, Konsesi
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
- WI-QC-01 Instruksi Kerja Kriteria Penerimaan Visual Bare Board
- WI-RWK-01 Instruksi Kerja Teknik Rework Bare Board
- FRM-QC-01 Laporan Inspeksi Lot
- FRM-QC-02 Tag Karantina
- FRM-QC-03 Permintaan Rework
- FRM-QC-04 Laporan Ketidaksesuaian (NCR)

## 8. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2 Desember 2026 | Penerbitan awal | Supervisor QC |