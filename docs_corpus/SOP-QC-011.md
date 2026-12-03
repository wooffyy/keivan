---
SOP-QC-011
Disposisi Rework, Scrap, Konsesi
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara peninjauan, pemilihan, pelaksanaan, dan pengesahan disposisi lot maupun unit papan kosong (bare board) yang tidak memenuhi kriteria mutu di PT Karya Daya Mikroelektronika (KDM), meliputi pengerjaan ulang (rework), pemusnahan (scrap), dan rilis dengan konsesi.

## 2. Ruang Lingkup

Prosedur ini berlaku untuk seluruh lot berstatus hold di Area Karantina QC maupun unit papan cacat individual yang dipisahkan saat inspeksi yang telah memiliki catatan pada FRM-QC-01 dan FRM-QC-04 (NCR). Prosedur ini melibatkan Supervisor QC, Teknisi Rework, Manajer QC, Operator AOI, dan Inspektur QC.

Teknik pelaksanaan pengerjaan ulang (rework) papan kosong diatur dalam WI-RWK-01, sedangkan tata cara penyimpanan karantina dan pemusnahan scrap diatur dalam SOP-QC-010 serta dicatat menggunakan FRM-QC-06.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| Disposisi | Keputusan akhir penanganan lot atau unit papan kosong yang tidak sesuai, yaitu rework, scrap, atau rilis dengan konsesi. |
| Rework | Pengerjaan ulang terkendali pada papan kosong untuk memperbaiki cacat sehingga memenuhi seluruh kriteria penerimaan, diajukan melalui FRM-QC-03. |
| Scrap | Penyisihan dan pemusnahan fisik lot atau unit papan kosong yang tidak layak pakai serta tidak dapat diperbaiki. |
| Rilis dengan konsesi | Persetujuan tertulis Manajer QC (dan pelanggan apabila disyaratkan kontrak) untuk meloloskan lot atau papan yang menyimpang dari standar. |
| Hold | Status lot yang ditahan sementara di Area Karantina QC dan dilarang berpindah ke proses berikutnya. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |
| FRM-QC-03 | Formulir Permintaan Rework yang diterbitkan Supervisor QC kepada Teknisi Rework. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot (format LOT-YYMMDD-NN), dikalikan 100%. |

## 4. Tanggung Jawab

| Jabatan | Tanggung jawab |
|---|---|
| Supervisor QC | Meninjau data ketidaksesuaian pada FRM-QC-01 dan FRM-QC-04, memeriksa izin kontrak pelanggan, menetapkan disposisi rework atau scrap, menerbitkan FRM-QC-03, mengawasi pemusnahan scrap (FRM-QC-06), dan mengajukan permohonan konsesi. |
| Teknisi Rework | Menerima FRM-QC-03, melaksanakan pengerjaan ulang sesuai WI-RWK-01, dan mencatat hasil rework pada FRM-QC-03. |
| Manajer QC | Meninjau eskalasi lot dengan tingkat cacat lebih dari 5%, mengesahkan rekomendasi disposisi lot eskalasi, menyetujui atau menolak rilis dengan konsesi, dan menutup FRM-QC-04. |
| Operator AOI | Menyediakan data FRM-QC-01 serta melakukan pemindaian ulang AOI pada lot hasil rework. |
| Inspektur QC | Melakukan pemeriksaan visual ulang terhadap lot hasil rework sesuai WI-QC-01. |

## 5. Prosedur

### 5.1 Peninjauan dan Penetapan Disposisi Awal

1. Supervisor QC menerima dan memeriksa kelengkapan data pada FRM-QC-01 Laporan Inspeksi Lot dan FRM-QC-04 Laporan Ketidaksesuaian (NCR) untuk lot berstatus hold.
2. Supervisor QC meninjau jenis cacat nyata (missing_hole, mouse_bite, open_circuit, short, spur, atau spurious_copper), jumlah papan cacat, dan tingkat keparahan pada FRM-QC-01.
3. Supervisor QC memeriksa apakah pengerjaan ulang diperbolehkan berdasarkan dokumen spesifikasi teknis produk (DOC-ENG-01) dan persyaratan kontrak pelanggan yang berlaku.
4. Supervisor QC memilih disposisi awal (rework, scrap, atau pengajuan rilis dengan konsesi) berdasarkan tingkat keparahan cacat dan kriteria teknis pada Bagian 6.
5. Supervisor QC mencatat keputusan disposisi terpilih pada FRM-QC-04.

### 5.2 Pelaksanaan Disposisi Rework

6. Supervisor QC mengisi FRM-QC-03 Permintaan Rework dengan mencantumkan ID lot (format LOT-YYMMDD-NN), daftar ID papan (format B-000123), jenis cacat, tingkat keparahan, dan acuan instruksi kerja perbaikan.
7. Supervisor QC menyerahkan FRM-QC-03 kepada Teknisi Rework sebagai perintah kerja resmi.
8. Teknisi Rework mengambil papan dari Area Karantina QC dan melaksanakan pengerjaan ulang sesuai FRM-QC-03 dan WI-RWK-01.
9. Teknisi Rework mencatat rincian tindakan perbaikan, jumlah papan yang selesai diperbaiki, dan jumlah papan yang gagal diperbaiki pada FRM-QC-03, lalu mengembalikannya kepada Supervisor QC.
10. Operator AOI dan Inspektur QC memeriksa ulang 100% papan hasil rework melalui pemindaian AOI dan pemeriksaan visual sesuai WI-QC-01, kemudian mencatat hasilnya pada FRM-QC-01 dan FRM-QC-04 (unit yang gagal rework ditetapkan sebagai scrap).

### 5.3 Pelaksanaan Disposisi Scrap

11. Supervisor QC menulis keputusan "scrap" beserta jumlah papan yang dimusnahkan pada FRM-QC-04.
12. Supervisor QC melaksanakan pemusnahan scrap dengan merusak fisik papan secara mekanis agar tidak dapat dipakai kembali, membuangnya ke wadah limbah scrap terkunci, dan mencatatnya pada FRM-QC-06 Berita Acara Pemusnahan Scrap.

### 5.4 Pengajuan dan Persetujuan Rilis dengan Konsesi

13. Supervisor QC mengajukan permohonan rilis dengan konsesi secara tertulis kepada Manajer QC dengan melampirkan FRM-QC-04 (NCR) dan FRM-QC-01.
14. Manajer QC meninjau permohonan konsesi berdasarkan tingkat keparahan cacat, batas toleransi fungsional pada WI-QC-01, dan persyaratan kontrak pelanggan.
15. Manajer QC menetapkan keputusan menyetujui atau menolak permohonan konsesi.
16. Manajer QC mencatat keputusan persetujuan atau penolakan beserta alasan teknis dan tanda tangan pada FRM-QC-04.
17. Supervisor QC menetapkan ulang disposisi menjadi rework atau scrap apabila Manajer QC menolak permohonan konsesi.
18. Manajer QC menyampaikan pemberitahuan tertulis dan meminta persetujuan pelanggan sebelum lot dirilis apabila penyimpangan memengaruhi spesifikasi kontrak pelanggan.

### 5.5 Ketentuan Khusus Lot Eskalasi

19. Manajer QC menerima laporan dan dokumen FRM-QC-04 untuk setiap lot yang memiliki tingkat cacat melebihi 5% sesuai SOP-QC-015.
20. Manajer QC meninjau langsung seluruh rekomendasi disposisi dari Supervisor QC pada lot eskalasi dan memberikan tanda tangan pengesahan akhir pada FRM-QC-04 sebelum disposisi dilaksanakan.

## 6. Kriteria dan Ambang

**Rumus tingkat cacat lot** (mengacu pada praktik umum industri):

**Tingkat cacat (%) = (Jumlah papan cacat ÷ Jumlah papan yang diinspeksi) × 100%**

**Matriks kewenangan disposisi:**

| Pilihan Disposisi | Pihak Penetap / Penyetuju | Formulir Wajib |
|---|---|---|
| Rework | Supervisor QC (disahkan Manajer QC bila lot > 5%) | FRM-QC-03, FRM-QC-04, FRM-QC-01 |
| Scrap | Supervisor QC (disahkan Manajer QC bila lot > 5%) | FRM-QC-04, FRM-QC-06 |
| Rilis dengan konsesi | Manajer QC (dan persetujuan pelanggan bila disyaratkan kontrak) | FRM-QC-04 |

**Kriteria pemilihan disposisi berdasarkan tingkat keparahan:**

| Tingkat Keparahan | Jenis Cacat | Ketentuan Disposisi |
|---|---|---|
| Kritis | open_circuit, short, missing_hole | Wajib ditetapkan **scrap**, kecuali kontrak pelanggan mengizinkan **rework** terbatas sesuai WI-RWK-01 atau pelanggan menyetujui **rilis dengan konsesi** secara tertulis. |
| Mayor | spurious_copper | Diprioritaskan untuk **rework** sesuai WI-RWK-01 apabila diizinkan kontrak, atau **rilis dengan konsesi** oleh Manajer QC bila jarak isolasi memenuhi WI-QC-01; ditetapkan **scrap** bila tidak dapat dibersihkan tanpa merusak jalur. |
| Minor | mouse_bite, spur | Dapat ditetapkan **rework** sesuai WI-RWK-01 atau **rilis dengan konsesi** oleh Manajer QC bila lebar jalur dan jarak isolasi memenuhi WI-QC-01; ditetapkan **scrap** bila melampaui batas toleransi. |

**Ambang batas penahanan dan eskalasi:**

| Kondisi | Tindakan Wajib |
|---|---|
| Tingkat cacat lot > 2% | Lot ditahan (hold) dan wajib melalui proses disposisi resmi |
| Tingkat cacat lot > 5% | Eskalasi kepada Manajer QC; seluruh keputusan disposisi wajib disahkan Manajer QC |

## 7. Dokumen dan Formulir Terkait

- SOP-QC-002 Klasifikasi Tingkat Keparahan Cacat
- SOP-QC-010 Karantina Lot Cacat
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
- DOC-ENG-01 Paket Data Teknis Papan (Gerber, Drill File, Gambar Kerja)
- WI-QC-01 Instruksi Kerja Kriteria Penerimaan Visual Bare Board
- WI-RWK-01 Instruksi Kerja Teknik Rework Bare Board
- FRM-QC-01 Laporan Inspeksi Lot
- FRM-QC-02 Tag Karantina
- FRM-QC-03 Permintaan Rework
- FRM-QC-04 Laporan Ketidaksesuaian (NCR)
- FRM-QC-06 Berita Acara Pemusnahan Scrap

## 8. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2 Desember 2026 | Penerbitan awal | Supervisor QC |