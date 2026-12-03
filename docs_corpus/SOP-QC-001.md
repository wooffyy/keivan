---
SOP-QC-001
Inspeksi Otomatis AOI Papan Kosong
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur alur inspeksi AOI (Automated Optical Inspection, inspeksi optik otomatis) per lot papan kosong (bare board) di PT Karya Daya Mikroelektronika (KDM), pembagian peran pelaksana, serta tata cara pencatatan hasil inspeksi pada formulir resmi.

## 2. Ruang Lingkup

Prosedur ini berlaku untuk setiap lot papan kosong yang masuk ke stasiun AOI sebelum tahap pelapisan pelindung jalur. Prosedur ini melibatkan Bagian QC (Operator AOI, Inspektur QC, Supervisor QC, Manajer QC), Bagian Rework (Teknisi Rework), dan Bagian Produksi (Operator Produksi).

Prosedur ini tidak mengatur rincian karantina lot (lihat SOP-QC-010), penetapan disposisi (lihat SOP-QC-011), maupun teknik pengerjaan ulang (lihat WI-RWK-01).

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| AOI | Automated Optical Inspection, pemeriksaan cacat visual papan kosong secara optik otomatis oleh mesin. |
| Papan | Satu unit papan sirkuit cetak kosong (bare board) dengan format ID B-000123. |
| Lot | Kumpulan papan dalam satu kelompok produksi dengan format ID LOT-YYMMDD-NN. |
| Papan cacat | Papan yang memiliki satu atau lebih cacat nyata setelah pemastian kandidat cacat. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot, dikalikan 100%. |
| Papan referensi (golden board) | Papan bebas cacat yang tervalidasi sebagai standar pembanding verifikasi harian mesin AOI. |
| Hold | Status lot yang ditahan sementara dan dilarang berpindah ke proses produksi berikutnya. |
| Verifikasi manual | Pemeriksaan visual oleh Inspektur QC terhadap sampel papan yang dinyatakan lolos oleh mesin AOI. |
| Konsesi | Persetujuan tertulis Manajer QC untuk merilis lot yang tidak memenuhi kriteria standar. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |
| Jenis cacat | Enam kategori cacat resmi KDM: missing_hole, mouse_bite, open_circuit, short, spur, dan spurious_copper. |

## 4. Tanggung Jawab

| Jabatan | Tanggung jawab |
|---|---|
| Operator AOI | Menjalankan verifikasi harian mesin AOI, melakukan pemindaian AOI per lot, mencatat hasil pada FRM-QC-01, menghitung tingkat cacat, dan menahan lot yang melewati ambang batas. |
| Inspektur QC | Memastikan kandidat cacat AOI, melakukan verifikasi manual atas sampel papan lolos AOI, dan mencatat hasilnya pada FRM-QC-01. |
| Supervisor QC | Menerima laporan lot hold, menerbitkan FRM-QC-04 (NCR), menetapkan disposisi rework atau scrap, dan menerbitkan FRM-QC-03. |
| Teknisi Rework | Menerima FRM-QC-03 dan melaksanakan pengerjaan ulang papan sesuai WI-RWK-01. |
| Manajer QC | Menerima eskalasi lot dengan tingkat cacat berlebih, menyetujui rilis dengan konsesi, dan menutup FRM-QC-04. |
| Operator Produksi | Menerima lot yang dinyatakan lolos inspeksi untuk diproses pada Lini Solder Mask dan Surface Finish. |

## 5. Prosedur

### 5.1 Verifikasi AOI Harian

1. Operator AOI mengambil papan referensi (golden board) dari tempat penyimpanan terkendali.
2. Operator AOI menjalankan pemindaian AOI pada papan referensi setiap hari pukul 07.00 sebelum inspeksi lot dimulai (lihat SOP-QC-012).
3. Operator AOI menyatakan verifikasi lolos apabila mesin AOI tidak mendeteksi cacat pada papan referensi.
4. Operator AOI mencatat hasil verifikasi harian pada FRM-QC-05 Lembar Verifikasi Harian Mesin AOI.
5. Operator AOI menghentikan penggunaan mesin dan melapor kepada Supervisor QC apabila verifikasi gagal.
6. Operator AOI menunda seluruh inspeksi lot hingga mesin ditangani dan Supervisor QC memberikan izin operasi.

### 5.2 Inspeksi AOI per Lot

7. Operator AOI memeriksa kesesuaian ID lot pada kartu kerja dengan format LOT-YYMMDD-NN.
8. Operator AOI memeriksa kesesuaian ID setiap papan dengan format B-000123.
9. Operator AOI memuat resep program inspeksi sesuai data teknis produk pada DOC-ENG-01 dan menjalankan pemindaian AOI pada seluruh papan dalam lot.
10. Operator AOI menyerahkan papan kandidat cacat kepada Inspektur QC untuk dipastikan sebagai cacat nyata atau deteksi palsu sesuai SOP-QC-013.
11. Operator AOI mencatat ID papan bercacat nyata beserta jenis cacatnya pada FRM-QC-01 Laporan Inspeksi Lot.
12. Operator AOI menentukan tingkat keparahan setiap cacat sesuai tabel pada Bagian 6 dan mencatatnya pada FRM-QC-01.
13. Operator AOI menghitung tingkat cacat lot menggunakan rumus pada Bagian 6 dan mencatat hasilnya pada FRM-QC-01.

### 5.3 Verifikasi Manual

14. Inspektur QC memilih secara acak sebanyak 5% dari jumlah papan yang dinyatakan lolos AOI dalam lot tersebut (lihat SOP-QC-014).
15. Inspektur QC memeriksa seluruh papan sampel secara visual dengan acuan kriteria pada WI-QC-01.
16. Inspektur QC mencatat hasil verifikasi manual beserta tingkat keparahan bila ditemukan cacat pada FRM-QC-01.

### 5.4 Keputusan Lot

17. Operator AOI menyatakan lot lolos apabila tingkat cacat lot tidak melebihi 2%, memisahkan papan individual yang bercacat ke wadah unit cacat, dan menyerahkan papan lolos kepada Operator Produksi untuk tahap Lini Solder Mask dan Surface Finish.
18. Operator AOI menahan (hold) lot apabila tingkat cacat lot melebihi 2% dan menulis status "hold" pada FRM-QC-01.
19. Operator AOI mengisi FRM-QC-02 Tag Karantina, menempelkannya pada lot hold, dan memindahkan lot ke area karantina QC sesuai SOP-QC-010.
20. Operator AOI melaporkan lot hold kepada Supervisor QC pada shift yang sama.
21. Supervisor QC mengeskalasikan lot kepada Manajer QC apabila tingkat cacat lot melebihi 5% sesuai SOP-QC-015.
22. Supervisor QC menerbitkan FRM-QC-04 (NCR) untuk setiap lot hold.
23. Supervisor QC menetapkan disposisi rework atau scrap sesuai SOP-QC-011, atau mengajukan rilis dengan konsesi kepada Manajer QC.
24. Supervisor QC menerbitkan FRM-QC-03 Permintaan Rework apabila disposisi yang ditetapkan adalah rework.
25. Teknisi Rework melaksanakan rework sesuai FRM-QC-03 dan WI-RWK-01.
26. Manajer QC mencatat persetujuan atau penolakan rilis dengan konsesi pada FRM-QC-04.

## 6. Kriteria dan Ambang

**Rumus tingkat cacat lot** (mengacu pada praktik umum industri):

**Tingkat cacat (%) = (Jumlah papan cacat ÷ Jumlah papan yang diinspeksi) × 100%**

**Tingkat keparahan cacat:**

| Tingkat Keparahan | Jenis Cacat |
|---|---|
| Kritis | open_circuit, short, missing_hole |
| Mayor | spurious_copper |
| Minor | mouse_bite, spur |

**Ambang batas inspeksi dan tindakan:**

| Kondisi | Tindakan Wajib |
|---|---|
| Verifikasi AOI harian pukul 07.00 | Wajib lolos pada papan referensi sebelum inspeksi lot dimulai |
| Papan lolos pemindaian AOI | Verifikasi manual secara acak sebesar 5% dari populasi lolos AOI |
| Tingkat cacat lot ≤ 2% | Lot lolos ke Lini Solder Mask dan Surface Finish (unit cacat individual dipisahkan) |
| Tingkat cacat lot > 2% | Lot ditahan (hold), pasang FRM-QC-02, dan terbitkan FRM-QC-04 |
| Tingkat cacat lot > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |

Kriteria penerimaan visual papan kosong mengacu pada praktik umum industri (kesesuaian lebar jalur, jarak isolasi minimum, kelengkapan lubang, dan kebersihan area non-konduktor) yang dirinci dalam WI-QC-01.

## 7. Dokumen dan Formulir Terkait

- SOP-QC-002 Klasifikasi Tingkat Keparahan Cacat
- SOP-QC-010 Karantina Lot Cacat
- SOP-QC-011 Disposisi Rework, Scrap, Konsesi
- SOP-QC-012 Verifikasi Harian Mesin AOI
- SOP-QC-013 Penanganan Deteksi Palsu AOI
- SOP-QC-014 Verifikasi Manual dengan Sampling
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
- WI-QC-01 Instruksi Kerja Kriteria Penerimaan Visual Bare Board
- WI-RWK-01 Instruksi Kerja Teknik Rework Bare Board
- DOC-ENG-01 Paket Data Teknis Papan (Gerber, Drill File, Gambar Kerja)
- FRM-QC-01 Laporan Inspeksi Lot
- FRM-QC-02 Tag Karantina
- FRM-QC-03 Permintaan Rework
- FRM-QC-04 Laporan Ketidaksesuaian (NCR)
- FRM-QC-05 Lembar Verifikasi Harian Mesin AOI

## 8. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2 Desember 2026 | Penerbitan awal | Supervisor QC |