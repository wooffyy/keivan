---
SOP-QC-015
Eskalasi Tingkat Cacat Berlebih
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara eskalasi apabila tingkat cacat lot papan kosong (bare board) melebihi 5% di PT Karya Daya Mikroelektronika (KDM). Prosedur ini memastikan pihak berwenang menerima laporan sebelum lot berpindah ke tahap berikutnya, ketidaksesuaian tercatat pada FRM-QC-04 Laporan Ketidaksesuaian (NCR), dan akar masalah ditindaklanjuti secara tuntas.

## 2. Ruang Lingkup

Prosedur ini berlaku untuk seluruh lot papan kosong yang diperiksa oleh Bagian QC di KDM dan memiliki tingkat cacat melewati ambang eskalasi. Prosedur ini mencakup deteksi dan penahanan lot, pemicu eskalasi, pihak yang wajib diberitahu, pengisian FRM-QC-04 (NCR), penetapan disposisi, serta analisis akar masalah untuk enam jenis cacat resmi KDM: missing_hole, mouse_bite, open_circuit, short, spur, dan spurious_copper.

Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Manajer QC, Teknisi Rework, Bagian Produksi, dan Bagian Maintenance. Rincian teknis perawatan dan perbaikan mesin diatur secara terpisah dalam SOP-MNT-016.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| AOI | Automated Optical Inspection, inspeksi visual optik otomatis oleh mesin pada papan kosong. |
| Papan | Satu unit papan sirkuit cetak kosong (bare board) dengan format ID B-000123. |
| Papan cacat | Papan kosong yang memiliki satu atau lebih cacat nyata setelah pemastian kandidat cacat maupun verifikasi manual. |
| Lot | Kumpulan papan dalam satu kelompok produksi dengan format ID LOT-YYMMDD-NN. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot, dikalikan 100%. |
| Hold | Status lot yang ditahan sementara di Area Karantina QC dan dilarang berpindah ke tahap produksi berikutnya. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |
| Konsesi | Persetujuan tertulis Manajer QC untuk merilis lot atau papan yang tidak memenuhi kriteria standar. |
| Eskalasi | Pelaporan resmi atas penyimpangan mutu tingkat tinggi kepada jabatan manajemen yang lebih tinggi untuk pengambilan keputusan. |

## 4. Tanggung Jawab

| Jabatan / Bagian | Tanggung jawab |
|---|---|
| Operator AOI | Menjalankan pemindaian AOI, mencatat jumlah papan bercacat nyata pada FRM-QC-01, menghitung tingkat cacat lot, menahan lot hold, serta mengisi dan memasang FRM-QC-02. |
| Inspektur QC | Memastikan kandidat cacat AOI, memeriksa secara manual 5% sampel papan lolos AOI, dan mencatat hasilnya pada FRM-QC-01. |
| Supervisor QC | Memverifikasi data FRM-QC-01, mengeskalasikan lot dengan tingkat cacat lebih dari 5% kepada Manajer QC, memberitahu Bagian Produksi dan Maintenance, mengisi FRM-QC-04, mengusulkan disposisi, menerbitkan FRM-QC-03, serta mengawasi pemusnahan scrap (FRM-QC-06). |
| Manajer QC | Menerima eskalasi lot berlebih, mengesahkan keputusan disposisi pada lot eskalasi, menyetujui atau menolak rilis dengan konsesi, menugaskan analisis akar masalah, dan menutup FRM-QC-04. |
| Teknisi Rework | Menerima FRM-QC-03 dan melaksanakan pengerjaan ulang papan sesuai WI-RWK-01 apabila diizinkan spesifikasi pelanggan. |
| Bagian Produksi dan Maintenance | Menerima pemberitahuan ketidaksesuaian dari Supervisor QC, menghentikan lini terkait bila diperlukan, serta memeriksa proses dan mesin sesuai SOP-MNT-016. |

## 5. Prosedur

### 5.1 Deteksi dan Penahanan Lot

1. Operator AOI menjalankan pemindaian AOI pada seluruh papan dalam lot yang masuk ke stasiun inspeksi sesuai SOP-QC-001.
2. Operator AOI mencatat jumlah papan bercacat nyata per jenis cacat pada FRM-QC-01 Laporan Inspeksi Lot setelah kandidat cacat dipastikan oleh Inspektur QC sesuai SOP-QC-013.
3. Operator AOI menghitung tingkat cacat lot menggunakan rumus pada Bagian 6 dan mencatat hasilnya pada FRM-QC-01.
4. Inspektur QC memverifikasi secara manual 5% dari populasi papan yang lolos AOI dan mencatat hasilnya pada FRM-QC-01 sesuai SOP-QC-014 (tingkat cacat lot dihitung ulang apabila ditemukan cacat tambahan).
5. Operator AOI menahan (hold) lot apabila tingkat cacat lot melebihi 2% dan menulis status "hold" pada FRM-QC-01.
6. Operator AOI mengisi FRM-QC-02 Tag Karantina dan menempelkannya pada fisik lot hold sesuai SOP-QC-010.
7. Operator AOI memindahkan lot hold ke rak penyimpanan di Area Karantina QC yang terkunci dan bertanda.
8. Operator AOI melaporkan lot hold kepada Supervisor QC pada shift yang sama dengan menyebutkan ID lot, tingkat cacat, dan jenis cacat dominan.

### 5.2 Eskalasi dan Pemberitahuan

9. Supervisor QC memeriksa kebenaran pencatatan data dan perhitungan tingkat cacat pada FRM-QC-01.
10. Supervisor QC melapor dan mengeskalasikan masalah secara langsung kepada Manajer QC apabila tingkat cacat lot melebihi 5%, sebelum lot berpindah ke tahap produksi berikutnya.
11. Supervisor QC memberitahu Bagian Produksi mengenai status lot yang tertahan dan potensi penyimpangan pada proses berjalan.
12. Supervisor QC memberitahu Bagian Maintenance apabila jenis cacat dominan berkaitan dengan lini etching atau pengeboran untuk ditindaklanjuti sesuai SOP-MNT-016.
13. Supervisor QC mencatat waktu pemberitahuan serta nama penerima laporan dari masing-masing bagian pada FRM-QC-04.

### 5.3 Pencatatan NCR

14. Supervisor QC membuka dan mengisi FRM-QC-04 Laporan Ketidaksesuaian (NCR) untuk setiap lot berstatus hold.
15. Supervisor QC mencatat ID lot (format LOT-YYMMDD-NN), daftar ID papan cacat (format B-000123), nama jenis cacat persis, jumlah papan cacat, dan persentase tingkat cacat pada FRM-QC-04.
16. Supervisor QC mencantumkan tingkat keparahan setiap jenis cacat (Kritis, Mayor, atau Minor) sesuai tabel pada Bagian 6.
17. Supervisor QC melampirkan salinan FRM-QC-01 pada berkas FRM-QC-04.
18. Supervisor QC menyerahkan berkas FRM-QC-04 kepada Manajer QC untuk lot dengan tingkat cacat melebihi 5%.

### 5.4 Keputusan dan Pelaksanaan Disposisi

19. Supervisor QC meninjau FRM-QC-04 beserta data lot dan mengusulkan disposisi rework, scrap, atau rilis dengan konsesi sesuai SOP-QC-011.
20. Manajer QC meninjau usulan disposisi untuk lot eskalasi (tingkat cacat > 5%) dan memberikan pengesahan tertulis pada FRM-QC-04 sebelum disposisi dijalankan.
21. Supervisor QC mencatat keputusan disposisi final yang telah disahkan pada FRM-QC-04.
22. Supervisor QC menerbitkan FRM-QC-03 Permintaan Rework apabila disposisi yang disahkan adalah rework dan diizinkan oleh spesifikasi kontrak pelanggan.
23. Teknisi Rework melaksanakan pengerjaan ulang sesuai FRM-QC-03 dan WI-RWK-01, kemudian menyerahkan lot untuk pemeriksaan ulang 100% oleh Operator AOI dan Inspektur QC.
24. Supervisor QC mengajukan permohonan tertulis kepada Manajer QC apabila lot diusulkan untuk rilis dengan konsesi, dan Manajer QC mencatat persetujuan atau penolakan pada FRM-QC-04.
25. Supervisor QC melaksanakan pemusnahan apabila disposisi ditetapkan scrap dengan cara merusak fisik papan secara mekanis agar tidak dapat digunakan kembali, membuangnya ke wadah limbah scrap terkunci, serta mencatatnya pada FRM-QC-06 Berita Acara Pemusnahan Scrap dan FRM-QC-04.
26. Supervisor QC melepas FRM-QC-02 Tag Karantina dari lot setelah syarat pelepasan hasil rework terpenuhi atau rilis dengan konsesi disetujui tertulis oleh Manajer QC.

### 5.5 Tindak Lanjut dan Tindakan Korektif

27. Manajer QC menugaskan pelaksanaan analisis akar masalah kepada Supervisor QC bersama Bagian Produksi dan Bagian Maintenance.
28. Supervisor QC mencatat hasil analisis akar masalah dan rencana tindakan korektif pada FRM-QC-04.
29. Supervisor QC menyampaikan umpan balik hasil analisis serta pencegahan keberulangan kepada bagian proses terkait.
30. Manajer QC memverifikasi efektivitas tindakan korektif dan menutup FRM-QC-04 setelah seluruh tindakan selesai dilaksanakan.

## 6. Kriteria dan Ambang

**Rumus tingkat cacat lot** (mengacu pada praktik umum industri):

**Tingkat cacat (%) = (Jumlah papan cacat ÷ Jumlah papan yang diinspeksi) × 100%**

Satu unit papan yang memiliki lebih dari satu cacat tetap dihitung sebagai satu papan cacat.

**Ambang batas dan tindakan wajib:**

| Kondisi | Tindakan Wajib |
|---|---|
| Tingkat cacat lot ≤ 2% | Lot lolos ke tahap berikutnya (unit cacat individual dipisahkan untuk didisposisi) |
| Tingkat cacat lot > 2% | Tahan lot (hold), pasang FRM-QC-02, pindahkan ke Area Karantina QC, dan isi FRM-QC-04 |
| Tingkat cacat lot > 5% | Eskalasi langsung kepada Manajer QC; disposisi wajib disahkan Manajer QC |
| Verifikasi manual | 5% dari populasi papan yang lolos AOI (terpisah dari ambang batas eskalasi) |
| Verifikasi AOI harian | Setiap hari pukul 07.00 menggunakan papan referensi sesuai SOP-QC-012 |

**Tingkat keparahan cacat:**

| Tingkat Keparahan | Jenis Cacat |
|---|---|
| Kritis | open_circuit, short, missing_hole |
| Mayor | spurious_copper |
| Minor | mouse_bite, spur |

Pilihan disposisi resmi yang tersedia meliputi rework, scrap, atau rilis dengan konsesi (dengan persetujuan Manajer QC).

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-010 Karantina Lot Cacat
- SOP-QC-011 Disposisi Rework, Scrap, Konsesi
- SOP-QC-012 Verifikasi Harian Mesin AOI
- SOP-QC-013 Penanganan Deteksi Palsu AOI
- SOP-QC-014 Verifikasi Manual dengan Sampling
- SOP-MNT-016 Perawatan Rutin Lini Etching dan Pengeboran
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