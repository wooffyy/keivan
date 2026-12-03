---
SOP-QC-010
Karantina Lot Cacat
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur syarat penahanan (hold) lot papan kosong (bare board), tata cara penggunaan FRM-QC-02 Tag Karantina, pengelolaan lokasi karantina, serta persyaratan pelepasan lot dari karantina di PT Karya Daya Mikroelektronika (KDM).

## 2. Ruang Lingkup

Prosedur ini berlaku untuk setiap lot papan kosong yang melewati ambang batas hold setelah inspeksi AOI (Automated Optical Inspection, inspeksi optik otomatis) maupun verifikasi manual. Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Teknisi Rework, Manajer QC, dan Operator Produksi.

Penyimpanan lot tertahan dilakukan di Area Karantina QC, yaitu ruang atau rak terkunci yang terpisah secara fisik dari jalur produksi dengan batas garis kuning dan papan penanda karantina. Batas waktu penetapan keputusan disposisi untuk setiap lot di dalam karantina maksimal 3 hari kerja sejak tanggal lot dinyatakan hold.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| Karantina | Penyimpanan fisik terpisah dan terkendali bagi lot berstatus hold untuk mencegah tercampur atau terproses ke tahap berikutnya. |
| Hold | Status lot yang ditahan sementara dan dilarang berpindah ke proses produksi berikutnya. |
| FRM-QC-02 | Formulir Tag Karantina berwarna mencolok yang wajib dipasang pada fisik lot berstatus hold. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot (format LOT-YYMMDD-NN), dikalikan 100%. |
| Papan cacat | Papan kosong dengan format ID B-000123 yang memiliki satu atau lebih cacat nyata. |
| Konsesi | Persetujuan tertulis Manajer QC untuk merilis lot atau papan yang tidak memenuhi kriteria standar. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |
| Disposisi | Keputusan akhir penanganan lot tidak sesuai, yaitu rework, scrap, atau rilis dengan konsesi. |

## 4. Tanggung Jawab

| Jabatan | Tanggung jawab |
|---|---|
| Operator AOI | Menyatakan status hold, mengisi dan memasang FRM-QC-02, memindahkan lot ke Area Karantina QC, serta menjalankan pemindaian ulang lot hasil rework. |
| Inspektur QC | Memeriksa ulang secara visual lot hasil rework sesuai WI-QC-01 sebelum dilepas dari karantina. |
| Supervisor QC | Menerima laporan lot hold, menerbitkan FRM-QC-04 (NCR), mengeskalasikan lot, menetapkan disposisi rework atau scrap, melepas FRM-QC-02, dan mengesahkan FRM-QC-06. |
| Teknisi Rework | Menerima FRM-QC-03 dan melaksanakan pengerjaan ulang papan di area rework sesuai WI-RWK-01. |
| Manajer QC | Menerima eskalasi lot dengan tingkat cacat lebih dari 5%, menyetujui atau menolak rilis dengan konsesi, dan menutup FRM-QC-04. |
| Operator Produksi | Menerima lot yang telah resmi dilepas dari karantina untuk dilanjutkan ke Lini Solder Mask dan Surface Finish. |

## 5. Prosedur

### 5.1 Penahanan dan Pemindahan ke Karantina

1. Operator AOI menghitung tingkat cacat lot menggunakan rumus pada Bagian 6 dan mencatat hasilnya pada FRM-QC-01 Laporan Inspeksi Lot.
2. Operator AOI menyatakan lot berstatus hold apabila tingkat cacat lot melebihi 2%.
3. Operator AOI menulis status "hold" pada FRM-QC-01.
4. Operator AOI mengisi FRM-QC-02 Tag Karantina dengan mencantumkan informasi wajib berupa ID lot (format LOT-YYMMDD-NN), tanggal penahanan, jumlah papan dalam lot, persentase tingkat cacat, jenis cacat dominan, dan status "hold".
5. Operator AOI menempelkan FRM-QC-02 pada wadah atau kemasan lot hold di posisi yang mudah terlihat.
6. Operator AOI memindahkan seluruh lot hold ke rak penyimpanan di dalam Area Karantina QC yang terkunci dan terpisah dari lot lolos inspeksi.
7. Operator AOI melaporkan status lot hold kepada Supervisor QC pada shift yang sama.

### 5.2 Eskalasi dan Pelaporan Ketidaksesuaian

8. Supervisor QC mengeskalasikan lot kepada Manajer QC apabila tingkat cacat lot melebihi 5% sesuai SOP-QC-015.
9. Supervisor QC menerbitkan FRM-QC-04 Laporan Ketidaksesuaian (NCR) untuk setiap lot yang masuk ke Area Karantina QC.

### 5.3 Pelaksanaan Disposisi dan Pelepasan dari Karantina

10. Supervisor QC menetapkan disposisi lot berupa rework atau scrap, atau mengajukan rilis dengan konsesi kepada Manajer QC sesuai SOP-QC-011 dalam batas waktu maksimal 3 hari kerja.
11. Supervisor QC mengisi FRM-QC-03 Permintaan Rework apabila disposisi yang ditetapkan adalah rework.
12. Teknisi Rework mengambil lot dari Area Karantina QC berdasarkan FRM-QC-03 dan melaksanakan pengerjaan ulang sesuai WI-RWK-01.
13. Operator AOI dan Inspektur QC memeriksa ulang 100% unit papan hasil rework menggunakan mesin AOI dan verifikasi visual sesuai WI-QC-01, lalu mencatat hasilnya pada FRM-QC-01 dan FRM-QC-04.
14. Manajer QC mencatat persetujuan atau penolakan rilis dengan konsesi pada FRM-QC-04 apabila lot diajukan untuk rilis dengan konsesi.
15. Supervisor QC melaksanakan pemusnahan apabila disposisi ditetapkan scrap dengan cara merusak fisik papan secara mekanis agar tidak dapat digunakan kembali, membuangnya ke wadah limbah scrap terkunci, dan mencatatnya pada FRM-QC-06 Berita Acara Pemusnahan Scrap serta FRM-QC-04.
16. Supervisor QC melepas FRM-QC-02 Tag Karantina dari lot setelah syarat pelepasan hasil rework terpenuhi atau konsesi disetujui secara tertulis oleh Manajer QC.
17. Supervisor QC menyerahkan lot yang resmi dilepas dari karantina kepada Operator Produksi untuk dilanjutkan ke tahap Lini Solder Mask dan Surface Finish, atau memindahkan wadah scrap ke penyimpanan limbah terpadu.

## 6. Kriteria dan Ambang

**Rumus tingkat cacat lot** (mengacu pada praktik umum industri):

**Tingkat cacat (%) = (Jumlah papan cacat ÷ Jumlah papan yang diinspeksi) × 100%**

**Ambang batas penahanan dan eskalasi:**

| Kondisi | Tindakan Wajib |
|---|---|
| Tingkat cacat lot > 2% | Lot berstatus hold, pasang FRM-QC-02, pindahkan ke Area Karantina QC, dan terbitkan FRM-QC-04 |
| Tingkat cacat lot > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |
| Batas waktu penyimpanan karantina | Maksimal 3 hari kerja untuk penetapan keputusan disposisi |

**Kewenangan disposisi pelepasan karantina:**

| Pilihan Disposisi | Pihak Penetap / Penyetuju | Formulir Pencatatan |
|---|---|---|
| Rework | Supervisor QC | FRM-QC-03, FRM-QC-04, FRM-QC-01 |
| Scrap | Supervisor QC | FRM-QC-04, FRM-QC-06 |
| Rilis dengan konsesi | Manajer QC | FRM-QC-04 |

**Syarat teknis pelepasan lot dari karantina:**

- Lot dilarang keluar dari Area Karantina QC sebelum disposisi disahkan dan FRM-QC-02 dilepas oleh Supervisor QC.
- Lot hasil rework hanya boleh dilepas apabila telah diperiksa ulang 100%, memenuhi seluruh kriteria penerimaan pada WI-QC-01, memiliki tingkat cacat hasil inspeksi ulang ≤ 2%, dan mendapat pengesahan Supervisor QC pada FRM-QC-04.
- Lot berstatus rilis dengan konsesi hanya boleh dilepas setelah terdapat tanda tangan persetujuan Manajer QC pada FRM-QC-04.

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-009 Pelaporan Hasil Inspeksi Lot
- SOP-QC-011 Disposisi Rework, Scrap, Konsesi
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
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