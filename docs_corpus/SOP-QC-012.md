---
SOP-QC-012
Verifikasi Harian Mesin AOI
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara pelaksanaan verifikasi harian mesin AOI (Automated Optical Inspection, inspeksi optik otomatis) setiap pukul 07.00, pembagian tanggung jawab pelaksana, serta tindakan korektif apabila mesin gagal verifikasi di PT Karya Daya Mikroelektronika (KDM).

## 2. Ruang Lingkup

Prosedur ini berlaku untuk seluruh mesin AOI yang digunakan memeriksa lot papan kosong (bare board) di Bagian QC. Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Manajer QC, serta Bagian Maintenance (Teknisi Maintenance dan Supervisor Maintenance).

Parameter pengujian optik dan program pemindaian papan referensi (golden board) mengacu pada paket data teknis pada DOC-ENG-01, sedangkan prosedur perbaikan dan kalibrasi teknis mesin dilaksanakan oleh Bagian Maintenance dengan pencatatan pada FRM-MNT-03.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| Verifikasi AOI harian | Pengujian akurasi dan kesiapan mesin AOI menggunakan papan referensi setiap hari sebelum inspeksi lot produksi dimulai. |
| Papan referensi (golden board) | Unit papan kosong bebas cacat yang telah tervalidasi dan disimpan terkendali sebagai standar pembanding mesin AOI. |
| FRM-QC-05 | Formulir Lembar Verifikasi Harian Mesin AOI untuk mencatat hasil pengujian harian mesin AOI. |
| Verifikasi lolos | Kondisi ketika mesin AOI memindai papan referensi dan tidak melaporkan adanya cacat apa pun. |
| Verifikasi gagal | Kondisi ketika mesin AOI melaporkan adanya temuan cacat pada papan referensi yang bebas cacat. |
| Lot | Kumpulan papan kosong dalam satu kelompok produksi dengan format ID LOT-YYMMDD-NN. |
| Hold | Status lot yang ditahan sementara di Area Karantina QC dan dilarang berpindah ke tahap berikutnya. |

## 4. Tanggung Jawab

| Jabatan / Bagian | Tanggung jawab |
|---|---|
| Operator AOI | Mengambil papan referensi, menjalankan verifikasi harian pukul 07.00, mencatat hasil pada FRM-QC-05, menghentikan inspeksi apabila verifikasi gagal, dan melapor kepada Supervisor QC. |
| Inspektur QC | Membantu memeriksa kondisi fisik papan referensi dan melakukan inspeksi visual manual ulang atas lot terdampak apabila terjadi kegagalan verifikasi. |
| Supervisor QC | Menerima laporan kegagalan verifikasi, berkoordinasi dengan Bagian Maintenance, menahan lot terdampak, mengeskalasikan kegagalan berulang kepada Manajer QC, serta memberikan izin operasi kembali. |
| Manajer QC | Menerima eskalasi apabila verifikasi tetap gagal setelah 2 kali percobaan, mesin berhenti beroperasi lebih dari 2 jam, atau terjadi kerusakan pada papan referensi. |
| Bagian Maintenance | Teknisi Maintenance dan Supervisor Maintenance memeriksa sistem optik, kamera, pencahayaan, dan konveyor mesin AOI, melakukan perbaikan atau kalibrasi, serta mencatatnya pada FRM-MNT-03. |

## 5. Prosedur

### 5.1 Pelaksanaan Verifikasi Harian

1. Operator AOI mengambil papan referensi (golden board) dari kotak penyimpanan terkendali di ruang QC dan memeriksa kebersihan permukaannya.
2. Operator AOI memuat program uji papan referensi sesuai DOC-ENG-01 dan menjalankan pemindaian AOI setiap hari pukul 07.00 sebelum inspeksi lot pertama dimulai.
3. Operator AOI membaca layar hasil pemindaian mesin AOI pada papan referensi.
4. Operator AOI menyatakan verifikasi lolos apabila mesin AOI tidak melaporkan temuan cacat apa pun pada papan referensi.
5. Operator AOI mencatat tanggal, waktu pengujian, identitas mesin AOI, dan status "lolos" pada FRM-QC-05 Lembar Verifikasi Harian Mesin AOI.
6. Operator AOI memulai pemindaian lot produksi dengan mencatat hasil inspeksi pada FRM-QC-01 Laporan Inspeksi Lot setelah verifikasi harian dinyatakan lolos.

### 5.2 Tindakan Apabila Verifikasi Gagal

7. Operator AOI menyatakan verifikasi gagal apabila mesin AOI melaporkan adanya temuan cacat pada papan referensi.
8. Operator AOI mencatat status "gagal" beserta jenis alarm atau lokasi temuan pada FRM-QC-05.
9. Operator AOI segera menghentikan pengoperasian mesin AOI tersebut dan dilarang menggunakannya untuk inspeksi lot.
10. Operator AOI melaporkan kegagalan verifikasi kepada Supervisor QC pada saat itu juga.
11. Operator AOI bersama Inspektur QC membersihkan permukaan papan referensi dan lensa optik luar dari debu ringan, lalu Supervisor QC meminta Teknisi Maintenance melakukan pemeriksaan sistem optik, pencahayaan, dan kalibrasi mesin dengan catatan pada FRM-MNT-03 apabila kegagalan tetap terjadi.
12. Operator AOI menjalankan pemindaian verifikasi ulang pada papan referensi setelah pembersihan atau penanganan oleh Teknisi Maintenance selesai.
13. Supervisor QC memeriksa catatan hasil verifikasi ulang pada FRM-QC-05 dan memberikan izin tertulis agar inspeksi lot dapat dilanjutkan setelah verifikasi ulang dinyatakan lolos.

### 5.3 Penanganan Kasus Khusus

14. Supervisor QC menahan (hold) seluruh lot yang telah diinspeksi menggunakan mesin AOI tersebut sejak waktu verifikasi lolos terakhir hingga saat mesin dinyatakan gagal dengan memasang FRM-QC-02 Tag Karantina, lalu mewajibkan pemindaian ulang setelah mesin lolos verifikasi atau pemeriksaan manual 100% oleh Inspektur QC.
15. Operator AOI dilarang memulai inspeksi lot apabila jadwal verifikasi pukul 07.00 terlewat, wajib segera menjalankan verifikasi papan referensi sebelum lot pertama dipindai, dan mencatat alasan keterlambatan pada FRM-QC-05 dengan diketahui Supervisor QC.
16. Supervisor QC membatasi pengulangan verifikasi maksimal sebanyak 2 kali percobaan sebelum mesin dihentikan penuh untuk perbaikan oleh Bagian Maintenance dan mengeskalasikan status mesin kepada Manajer QC.

## 6. Kriteria dan Ambang

**Jadwal dan kriteria verifikasi harian mesin AOI:**

| Parameter | Ketentuan Wajib |
|---|---|
| Jadwal verifikasi rutin | Setiap hari pukul 07.00 (wajib selesai sebelum inspeksi lot pertama) |
| Objek pengujian | Papan referensi (golden board) bebas cacat sesuai DOC-ENG-01 |
| Kriteria verifikasi lolos | Mesin AOI melaporkan 0 cacat pada papan referensi |
| Kriteria verifikasi gagal | Mesin AOI melaporkan ≥ 1 cacat pada papan referensi |
| Batas percobaan ulang | Maksimal 2 kali percobaan sebelum mesin dihentikan dan dieskalasikan |
| Batas waktu eskalasi gangguan | Mesin terhenti > 2 jam atau terjadi kerusakan pada papan referensi |
| Formulir pencatatan | FRM-QC-05 Lembar Verifikasi Harian Mesin AOI |

Inspeksi lot dilarang dimulai sebelum verifikasi harian dinyatakan lolos. Ambang batas inspeksi lot (lot hold > 2%, eskalasi > 5%, dan verifikasi manual 5%) mengacu pada SOP-QC-001.

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-010 Karantina Lot Cacat
- DOC-ENG-01 Paket Data Teknis Papan (Gerber, Drill File, Gambar Kerja)
- FRM-QC-01 Laporan Inspeksi Lot
- FRM-QC-02 Tag Karantina
- FRM-MNT-03 Catatan Perbaikan dan Tindakan Korektif Mesin
- FRM-QC-05 Lembar Verifikasi Harian Mesin AOI

## 8. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2 Desember 2026 | Penerbitan awal | Supervisor QC |