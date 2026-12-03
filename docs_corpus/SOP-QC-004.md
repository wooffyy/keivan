---
SOP-QC-004
Penanganan Cacat Jenis Mouse Bite
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara pemastian, pengklasifikasian, pelaporan, dan penetapan disposisi papan kosong (bare board) yang memiliki cacat jenis mouse_bite di PT Karya Daya Mikroelektronika (KDM).

## 2. Ruang Lingkup

Prosedur ini berlaku untuk setiap temuan cacat mouse_bite pada papan kosong yang terdeteksi melalui AOI (Automated Optical Inspection, inspeksi optik otomatis) maupun verifikasi manual. Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Teknisi Rework, Manajer QC, serta koordinasi dengan Bagian Produksi dan Bagian Maintenance.

Jenis cacat lainnya diatur dalam SOP penanganan cacat masing-masing, sedangkan teknis pengerjaan ulang (rework) papan diatur dalam WI-RWK-01.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| mouse_bite | Cekungan tidak beraturan pada tepi jalur konduktor atau tepi papan kosong (padanan istilah umum industri: nick atau pengurangan lebar konduktor). |
| Penyebab umum | Proses etsa (etching) yang tidak merata, cacat lapisan resist, atau proses pemotongan tepi papan (depaneling) yang kasar. |
| Dampak umum | Jalur konduktor menyempit sehingga hambatan listrik meningkat dan berisiko putus saat menerima beban termal. |
| Papan cacat | Papan dengan format ID B-000123 yang memiliki satu atau lebih cacat nyata. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot (format LOT-YYMMDD-NN), dikalikan 100%. |
| Verifikasi manual | Pemeriksaan visual oleh Inspektur QC terhadap kandidat cacat AOI maupun sampel papan yang lolos AOI. |
| Hold | Status lot yang ditahan sementara di area karantina dan dilarang berpindah ke proses berikutnya. |
| Konsesi | Persetujuan tertulis Manajer QC untuk merilis lot atau papan yang tidak memenuhi kriteria standar. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |

## 4. Tanggung Jawab

| Jabatan / Bagian | Tanggung jawab |
|---|---|
| Operator AOI | Mencatat papan kandidat cacat mouse_bite, mencatat hasil cacat nyata pada FRM-QC-01, menghitung tingkat cacat lot, dan menahan lot yang melewati ambang batas. |
| Inspektur QC | Memastikan kandidat cacat AOI, melakukan verifikasi manual atas sampel papan lolos AOI dengan acuan WI-QC-01, dan mencatat hasilnya pada FRM-QC-01. |
| Supervisor QC | Menerima laporan lot hold, menerbitkan FRM-QC-04 (NCR), berkoordinasi dengan Bagian Produksi dan Maintenance, menetapkan disposisi rework atau scrap, serta menerbitkan FRM-QC-03. |
| Teknisi Rework | Menerima FRM-QC-03 dan melaksanakan pengerjaan ulang sesuai WI-RWK-01 apabila diizinkan spesifikasi pelanggan. |
| Manajer QC | Menerima eskalasi lot dengan tingkat cacat berlebih, menyetujui atau menolak rilis dengan konsesi, dan menutup FRM-QC-04. |
| Bagian Produksi dan Maintenance | Memeriksa proses etsa (etching), kondisi lapisan resist, dan mesin pemotongan tepi berdasarkan laporan ketidaksesuaian dari QC. |

## 5. Prosedur

### 5.1 Verifikasi Cacat Mouse Bite

1. Operator AOI menyerahkan papan yang ditandai AOI sebagai kandidat cacat mouse_bite kepada Inspektur QC untuk dipastikan sebagai cacat nyata sesuai SOP-QC-013.
2. Operator AOI mencatat setiap papan yang terkonfirmasi memiliki mouse_bite, yaitu ID papan (format B-000123) dan jenis cacat "mouse_bite", pada FRM-QC-01 Laporan Inspeksi Lot.
3. Operator AOI menulis tingkat keparahan "Minor" di samping jenis cacat mouse_bite pada FRM-QC-01.
4. Inspektur QC memilih secara acak sebanyak 5% dari papan yang dinyatakan lolos AOI untuk diverifikasi secara manual sesuai SOP-QC-014.
5. Inspektur QC memeriksa tepi jalur konduktor dan tepi papan pada sampel terpilih dengan membandingkan batas ukuran cekungan yang diterima terhadap kriteria pada WI-QC-01 dan dimensi jalur pada DOC-ENG-01.
6. Inspektur QC mencatat setiap temuan mouse_bite yang melampaui batas toleransi beserta tingkat keparahan "Minor" pada FRM-QC-01.

### 5.2 Penilaian Lot

7. Operator AOI menghitung tingkat cacat lot menggunakan rumus pada Bagian 6 dan mencatat hasilnya pada FRM-QC-01.
8. Operator AOI menyatakan lot lolos apabila tingkat cacat lot tidak melebihi 2%, memisahkan unit papan individual yang memiliki mouse_bite ke wadah unit cacat, dan menyerahkan papan lolos ke tahap produksi berikutnya.
9. Operator AOI menahan (hold) lot apabila tingkat cacat lot melebihi 2% dan menulis status "hold" pada FRM-QC-01.
10. Operator AOI mengisi FRM-QC-02 Tag Karantina, menempelkannya pada lot hold, dan memindahkan lot ke area karantina QC sesuai SOP-QC-010.
11. Operator AOI melaporkan lot hold kepada Supervisor QC pada shift yang sama.
12. Supervisor QC mengeskalasikan lot kepada Manajer QC apabila tingkat cacat lot melebihi 5% sesuai SOP-QC-015.

### 5.3 Pelaporan dan Disposisi

13. Supervisor QC menerbitkan FRM-QC-04 (NCR) untuk lot hold dengan mencantumkan jenis cacat mouse_bite, tingkat keparahan Minor, dan dugaan penyebab sesuai Bagian 3.
14. Supervisor QC memberitahu Bagian Produksi dan Bagian Maintenance untuk memeriksa proses etsa (etching), lapisan resist, serta mesin pemotongan tepi sesuai SOP-MNT-016.
15. Supervisor QC menetapkan disposisi untuk lot hold maupun unit papan cacat individual yang dipisahkan dari lot lolos sesuai ketentuan pada Bagian 6 dan SOP-QC-011.
16. Supervisor QC mengisi FRM-QC-03 Permintaan Rework apabila disposisi rework ditetapkan dan diizinkan oleh spesifikasi kontrak pelanggan.
17. Teknisi Rework melaksanakan pengerjaan ulang sesuai FRM-QC-03 dan WI-RWK-01.
18. Manajer QC mencatat persetujuan atau penolakan rilis dengan konsesi pada FRM-QC-04 apabila diajukan konsesi.

## 6. Kriteria dan Ambang

**Rumus tingkat cacat lot** (mengacu pada praktik umum industri):

**Tingkat cacat (%) = (Jumlah papan cacat ÷ Jumlah papan yang diinspeksi) × 100%**

**Tingkat keparahan cacat:**

| Jenis Cacat | Tingkat Keparahan |
|---|---|
| mouse_bite | Minor |

Cacat lain yang termasuk tingkat keparahan Minor adalah spur (lihat SOP-QC-002).

**Ambang batas dan tindakan wajib:**

| Kondisi | Tindakan Wajib |
|---|---|
| Papan lolos pemindaian AOI | Verifikasi manual secara acak sebesar 5% dari populasi lolos AOI |
| Tingkat cacat lot ≤ 2% | Lot lolos ke tahap berikutnya; unit papan dengan mouse_bite dipisahkan untuk didisposisi |
| Tingkat cacat lot > 2% | Lot ditahan (hold), pasang FRM-QC-02, dan terbitkan FRM-QC-04 |
| Tingkat cacat lot > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |

**Pengaruh tingkat keparahan Minor terhadap disposisi:**

Karena mouse_bite termasuk cacat Minor, unit maupun lot bercacat mouse_bite dapat ditetapkan untuk pengerjaan ulang (**rework**) seperti penghalusan tepi papan atau perbaikan jalur sesuai WI-RWK-01, atau disetujui untuk **rilis dengan konsesi** oleh Manajer QC apabila lebar jalur efektif dan integritas tepi papan masih memenuhi batas toleransi pada WI-QC-01. Unit yang cekungannya mengurangi lebar jalur melampaui batas toleransi dan tidak dapat diperbaiki wajib ditetapkan **scrap**.

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-002 Klasifikasi Tingkat Keparahan Cacat
- SOP-QC-010 Karantina Lot Cacat
- SOP-QC-011 Disposisi Rework, Scrap, Konsesi
- SOP-QC-013 Penanganan Deteksi Palsu AOI
- SOP-QC-014 Verifikasi Manual dengan Sampling
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
- SOP-MNT-016 Perawatan Rutin Lini Etching dan Pengeboran
- DOC-ENG-01 Paket Data Teknis Papan (Gerber, Drill File, Gambar Kerja)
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