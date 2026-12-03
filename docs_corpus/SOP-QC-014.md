---
SOP-QC-014
Verifikasi Manual dengan Sampling
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara pemilihan sampel sebesar 5% dari papan kosong (bare board) yang lolos pemindaian AOI (Automated Optical Inspection, inspeksi optik otomatis), pelaksanaan pemeriksaan visual secara manual, pencatatan hasil pada FRM-QC-01, serta tindak lanjut apabila ditemukan cacat pada sampel di PT Karya Daya Mikroelektronika (KDM).

## 2. Ruang Lingkup

Prosedur ini berlaku untuk seluruh unit papan kosong yang dinyatakan lolos oleh mesin AOI pada setiap lot produksi. Papan yang ditandai oleh mesin AOI sebagai kandidat cacat tidak diatur dalam prosedur ini melainkan pada SOP-QC-013. Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Manajer QC, serta Bagian Maintenance.

Pemeriksaan visual papan sampel dilaksanakan di stasiun verifikasi QC menggunakan alat bantu berupa lampu pembesar berlampu (illuminated magnifier) dan mikroskop stereo inspeksi dengan pencahayaan terarah.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| Papan lolos AOI | Unit papan kosong dengan format ID B-000123 yang tidak ditandai sebagai kandidat cacat oleh mesin AOI. |
| Verifikasi manual | Pemeriksaan visual oleh Inspektur QC terhadap sampel papan lolos AOI untuk memastikan tidak ada cacat yang terlewat oleh mesin. |
| Sampel | Sejumlah papan terpilih dari populasi papan lolos AOI dalam satu lot (format LOT-YYMMDD-NN) untuk diperiksa secara manual. |
| Pemilihan acak | Metode pengambilan sampel tanpa pola atau urutan tertentu sehingga setiap papan lolos AOI memiliki peluang terpilih yang sama. |
| Papan cacat | Papan kosong yang memiliki satu atau lebih cacat nyata baik dari pemindaian AOI maupun temuan verifikasi manual. |
| Tingkat cacat | Persentase jumlah total papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot, dikalikan 100%. |
| Jenis cacat | Enam kategori cacat resmi KDM: missing_hole, mouse_bite, open_circuit, short, spur, dan spurious_copper. |

## 4. Tanggung Jawab

| Jabatan / Bagian | Tanggung jawab |
|---|---|
| Operator AOI | Menyediakan daftar papan lolos AOI pada FRM-QC-01, menghitung ulang tingkat cacat lot apabila ada temuan verifikasi manual, menahan lot hold, dan menjalankan verifikasi ulang mesin AOI. |
| Inspektur QC | Menghitung ukuran sampel, memilih sampel secara acak, memeriksa papan sampel menggunakan alat bantu optik sesuai WI-QC-01, mencatat hasil pada FRM-QC-01, dan melakukan penyaringan 100% bila ditemukan cacat. |
| Supervisor QC | Menerima laporan temuan cacat pada papan lolos AOI, menghentikan sementara mesin AOI terdampak, berkoordinasi dengan Bagian Maintenance, menerbitkan FRM-QC-04 (NCR), dan mengeskalasikan lot. |
| Manajer QC | Menerima eskalasi apabila total tingkat cacat lot setelah pembaruan melebihi 5% sesuai SOP-QC-015. |
| Bagian Maintenance | Memeriksa sistem optik, pencahayaan, dan parameter sensitivitas program mesin AOI apabila ditemukan cacat yang lolos dari deteksi mesin, serta mencatatnya pada FRM-MNT-03. |

## 5. Prosedur

### 5.1 Pemilihan Sampel

1. Inspektur QC mengambil daftar dan jumlah papan yang dinyatakan lolos pemindaian AOI dari formulir FRM-QC-01 Laporan Inspeksi Lot.
2. Inspektur QC memastikan jumlah populasi papan lolos AOI pada lot tersebut.
3. Inspektur QC menghitung ukuran sampel awal sebesar 5% dari jumlah papan lolos AOI.
4. Inspektur QC membulatkan hasil perhitungan ukuran sampel ke atas ke bilangan bulat terdekat apabila menghasilkan angka desimal (contoh: 5% dari 45 papan adalah 2,25, dibulatkan ke atas menjadi 3 papan).
5. Inspektur QC menetapkan ukuran sampel minimum sebanyak 1 papan apabila populasi papan lolos AOI berjumlah 20 papan atau kurang (atau 100% apabila populasi hanya berjumlah 1 papan).
6. Inspektur QC memilih papan sampel secara acak menggunakan generator angka acak pada komputer stasiun QC atau tabel angka acak berdasarkan nomor urut papan lolos AOI.
7. Inspektur QC menulis seluruh ID papan sampel (format B-000123) pada kolom verifikasi manual di FRM-QC-01.

### 5.2 Pemeriksaan Visual Sampel

8. Inspektur QC memeriksa setiap papan sampel secara visual menyeluruh pada kedua sisi permukaan menggunakan lampu pembesar berlampu atau mikroskop stereo inspeksi.
9. Inspektur QC memeriksa keberadaan keenam jenis cacat (missing_hole, mouse_bite, open_circuit, short, spur, dan spurious_copper) dengan mengacu pada kriteria penerimaan pada WI-QC-01 dan data rancangan produk pada DOC-ENG-01 (Gerber File, Drill File, dan Gambar Kerja).
10. Inspektur QC menulis keterangan "tidak ada cacat" pada FRM-QC-01 di samping ID papan sampel yang bebas cacat.
11. Inspektur QC menulis nama jenis cacat persis sesuai daftar pada Bagian 3 di samping ID papan sampel apabila ditemukan cacat.
12. Inspektur QC menulis tingkat keparahan (Kritis, Mayor, atau Minor) di samping setiap temuan cacat sesuai tabel klasifikasi pada Bagian 6.

### 5.3 Pelaporan dan Tindak Lanjut Temuan

13. Inspektur QC segera melaporkan kepada Supervisor QC pada shift yang sama apabila ditemukan cacat pada papan sampel yang sebelumnya dinyatakan lolos oleh mesin AOI.
14. Operator AOI menghitung ulang tingkat cacat lot dengan menjumlahkan papan cacat nyata hasil AOI dan papan cacat temuan verifikasi manual, membaginya dengan total papan yang diinspeksi dalam lot dikalikan 100%, lalu memperbarui angka pada FRM-QC-01.
15. Inspektur QC memperluas pemeriksaan menjadi penyaringan manual 100% terhadap seluruh populasi papan lolos AOI pada lot tersebut apabila ditemukan minimal 1 papan cacat pada sampel awal 5%.
16. Supervisor QC menghentikan sementara pengoperasian mesin AOI terkait apabila ditemukan cacat yang lolos dari pemindaian mesin, memerintahkan Operator AOI menjalankan verifikasi papan referensi sesuai SOP-QC-012, dan meminta Bagian Maintenance memeriksa sensitivitas program serta sistem optik mesin dengan pencatatan pada FRM-MNT-03.
17. Operator AOI menahan (hold) lot apabila total tingkat cacat lot yang telah diperbarui melebihi 2%, memasang FRM-QC-02 Tag Karantina, dan memindahkan lot ke Area Karantina QC sesuai SOP-QC-010.
18. Supervisor QC menerbitkan FRM-QC-04 (NCR) untuk lot hold dan mengeskalasikan lot kepada Manajer QC apabila total tingkat cacat lot melebihi 5% sesuai SOP-QC-015.

## 6. Kriteria dan Ambang

**Rumus perhitungan:**

- **Jumlah sampel awal = Pembulatan ke atas dari (5% × Jumlah papan lolos AOI)** (minimum 1 papan untuk lot ≤ 20 papan)
- **Tingkat cacat lot (%) = ((Jumlah papan cacat AOI + Jumlah papan cacat verifikasi manual) ÷ Jumlah seluruh papan yang diinspeksi) × 100%**

**Ketentuan sampling dan ambang batas:**

| Parameter / Kondisi | Ketentuan dan Tindakan Wajib |
|---|---|
| Populasi sampling | Seluruh papan yang dinyatakan lolos pemindaian mesin AOI dalam satu lot |
| Ukuran sampel awal | 5% dari populasi papan lolos AOI (dibulatkan ke atas; minimal 1 papan) |
| Metode pemilihan sampel | Acak menggunakan generator angka acak atau tabel angka acak |
| Temuan ≥ 1 papan cacat pada sampel | Perluas pemeriksaan menjadi penyaringan manual 100% atas sisa papan lolos AOI dan evaluasi mesin AOI (SOP-QC-012 / FRM-MNT-03) |
| Tingkat cacat lot diperbarui ≤ 2% | Lot lolos ke tahap produksi berikutnya (unit cacat individual dipisahkan) |
| Tingkat cacat lot diperbarui > 2% | Lot ditahan (hold), pasang FRM-QC-02, dan terbitkan FRM-QC-04 |
| Tingkat cacat lot diperbarui > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |

**Tingkat keparahan cacat:**

| Tingkat Keparahan | Jenis Cacat |
|---|---|
| Kritis | open_circuit, short, missing_hole |
| Mayor | spurious_copper |
| Minor | mouse_bite, spur |

**Dasar penetapan ukuran sampel:**

Penetapan ukuran sampel audit sebesar 5% disertai aturan perluasan penyaringan menjadi 100% apabila ditemukan cacat merupakan kebijakan pengendalian mutu internal KDM berbasis praktik audit penerimaan (acceptance sampling) pasca-inspeksi otomatis untuk mendeteksi kegagalan deteksi mesin (escape) secara dini tanpa menghambat aliran lot yang stabil.

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-002 Klasifikasi Tingkat Keparahan Cacat
- SOP-QC-009 Pelaporan Hasil Inspeksi Lot
- SOP-QC-010 Karantina Lot Cacat
- SOP-QC-012 Verifikasi Harian Mesin AOI
- SOP-QC-013 Penanganan Deteksi Palsu AOI
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
- DOC-ENG-01 Paket Data Teknis Papan (Gerber, Drill File, Gambar Kerja)
- WI-QC-01 Instruksi Kerja Kriteria Penerimaan Visual Bare Board
- FRM-QC-01 Laporan Inspeksi Lot
- FRM-QC-02 Tag Karantina
- FRM-QC-04 Laporan Ketidaksesuaian (NCR)
- FRM-MNT-03 Catatan Perbaikan dan Tindakan Korektif Mesin

## 8. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2 Desember 2026 | Penerbitan awal | Supervisor QC |