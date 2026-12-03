---
SOP-QC-017
Keluhan dan Retur Pelanggan
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara penerimaan keluhan pelanggan, penelusuran lot produksi asal, penanganan fisik papan kosong (bare board) yang diretur, penetapan disposisi, serta pencatatan tindakan korektif pada FRM-QC-04 Laporan Ketidaksesuaian (NCR) di PT Karya Daya Mikroelektronika (KDM). Prosedur ini memastikan setiap keluhan pelanggan tertangani secara tertelusur dan dijawab tepat waktu.

## 2. Ruang Lingkup

Prosedur ini berlaku untuk seluruh keluhan dan pengembalian (retur) papan kosong dari pelanggan KDM yang berkaitan dengan enam jenis cacat resmi KDM, yaitu missing_hole, mouse_bite, open_circuit, short, spur, dan spurious_copper. Prosedur ini melibatkan Bagian QC (Operator AOI, Inspektur QC, Supervisor QC, Manajer QC), Bagian Rework (Teknisi Rework), Bagian Produksi, dan Bagian Maintenance.

Prosedur ini tidak mengatur penggantian biaya, nota kredit, klaim komersial, maupun penyelesaian sengketa kontrak di luar aspek teknis mutu produk.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| Keluhan | Pemberitahuan resmi dari pelanggan bahwa papan kosong yang diterima tidak memenuhi kriteria mutu atau spesifikasi teknis. |
| Retur | Pengembalian fisik papan kosong dari pelanggan ke KDM untuk diverifikasi dan ditindaklanjuti. |
| Papan | Satu unit papan sirkuit cetak kosong (bare board) dengan format ID B-000123. |
| Lot | Kumpulan papan dalam satu kelompok produksi dengan format ID LOT-YYMMDD-NN. |
| AOI | Automated Optical Inspection, inspeksi visual optik otomatis oleh mesin pada papan kosong. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi, dikalikan 100%. |
| Konsesi | Persetujuan tertulis Manajer QC (dan pelanggan apabila disyaratkan kontrak) untuk merilis papan yang tidak memenuhi kriteria standar. |
| Hold | Status papan atau lot yang ditahan sementara di Area Karantina QC dan dilarang berpindah ke proses berikutnya. |

## 4. Tanggung Jawab

| Jabatan / Bagian | Tanggung jawab |
|---|---|
| Supervisor QC | Menerima keluhan pelanggan, memastikan kelengkapan data keluhan, menugaskan penelusuran lot asal, membuka dan mengisi FRM-QC-04 (NCR), menahan lot internal terdampak, menetapkan disposisi rework atau scrap, menerbitkan FRM-QC-03, serta mengawasi pemusnahan scrap (FRM-QC-06). |
| Inspektur QC | Menelusuri arsip FRM-QC-01 lot asal, memeriksa kesesuaian ID papan retur, memastikan kandidat cacat AOI, melakukan verifikasi manual sesuai WI-QC-01, dan melaporkan hasilnya kepada Supervisor QC. |
| Operator AOI | Menahan lot internal terdampak dengan FRM-QC-02, menjalankan pemindaian AOI pada papan retur, dan menghitung tingkat cacat papan retur. |
| Manajer QC | Menerima eskalasi apabila tingkat cacat melebihi 5%, mengesahkan disposisi pada lot/retur eskalasi, menyetujui atau menolak konsesi, menyampaikan jawaban resmi kepada pelanggan, dan menutup FRM-QC-04. |
| Teknisi Rework | Menerima FRM-QC-03 dan melaksanakan pengerjaan ulang papan retur sesuai WI-RWK-01 apabila diizinkan spesifikasi kontrak pelanggan. |
| Bagian Produksi dan Maintenance | Memeriksa proses produksi dan komponen mesin yang berkaitan dengan jenis cacat terkonfirmasi sesuai SOP-MNT-016. |

## 5. Prosedur

### 5.1 Penerimaan Keluhan Pelanggan

1. Supervisor QC menerima keluhan pelanggan yang masuk secara tertulis maupun lisan dan mencatat tanggal serta waktu penerimaan keluhan.
2. Supervisor QC mencatat informasi wajib keluhan meliputi nama pelanggan, ID lot (format LOT-YYMMDD-NN), daftar ID papan (format B-000123), jenis cacat yang dikeluhkan, serta jumlah unit papan terdampak.
3. Supervisor QC meminta kelengkapan data atau bukti pendukung kepada pelanggan apabila informasi awal belum lengkap.
4. Supervisor QC membuka formulir FRM-QC-04 Laporan Ketidaksesuaian (NCR) untuk mencatat rincian keluhan pelanggan dan menyampaikan tanggapan awal penerimaan keluhan kepada pelanggan maksimal 1 hari kerja.
5. Supervisor QC menugaskan Inspektur QC untuk melakukan penelusuran lot produksi asal pada hari kerja yang sama.

### 5.2 Penelusuran Lot Asal

6. Inspektur QC mencari dan memeriksa arsip FRM-QC-01 Laporan Inspeksi Lot untuk ID lot yang dikeluhkan oleh pelanggan.
7. Inspektur QC membandingkan riwayat hasil inspeksi lot tersebut dengan jenis cacat yang dilaporkan oleh pelanggan.
8. Inspektur QC memeriksa catatan produksi untuk mengidentifikasi apakah terdapat lot lain dari lini atau periode proses yang sama yang masih berada di fasilitas KDM dan berpotensi terdampak.
9. Supervisor QC memerintahkan Operator AOI untuk menahan (hold) seluruh lot terdampak yang masih berada di KDM apabila ditemukan indikasi penyimpangan serupa.
10. Operator AOI mengisi FRM-QC-02 Tag Karantina, menempelkannya pada lot yang ditahan, dan memindahkannya ke Area Karantina QC sesuai SOP-QC-010.
11. Inspektur QC menyerahkan laporan hasil penelusuran lot asal kepada Supervisor QC.
12. Supervisor QC mencatat seluruh hasil penelusuran pada FRM-QC-04.

### 5.3 Penanganan Fisik Papan Retur

13. Inspektur QC menerima kiriman papan retur dari pelanggan dan mencocokkan ID papan (format B-000123) dengan data pada FRM-QC-04.
14. Operator AOI mengisi FRM-QC-02 Tag Karantina dengan keterangan status retur dan menempelkannya pada wadah papan retur.
15. Inspektur QC memisahkan dan menyimpan papan retur di zona khusus pada Area Karantina QC agar tidak tercampur dengan lot produksi reguler.
16. Operator AOI menjalankan pemindaian AOI pada seluruh papan retur sesuai SOP-QC-001.
17. Inspektur QC memastikan setiap kandidat cacat hasil AOI sesuai SOP-QC-013 serta melakukan verifikasi manual sebesar 5% terhadap papan retur yang lolos AOI sesuai SOP-QC-014 dengan acuan kriteria pada WI-QC-01.
18. Operator AOI menghitung tingkat cacat papan retur menggunakan rumus pada Bagian 6.
19. Inspektur QC melaporkan jenis cacat nyata yang terkonfirmasi beserta tingkat keparahannya kepada Supervisor QC.
20. Supervisor QC mencatat jenis cacat terkonfirmasi pada FRM-QC-04, atau mencatat status "keluhan tidak terbukti" pada FRM-QC-04 apabila hasil pemeriksaan memastikan seluruh papan retur bebas cacat.

### 5.4 Eskalasi dan Disposisi Papan Retur

21. Operator AOI melaporkan hasil inspeksi papan retur kepada Supervisor QC pada shift yang sama apabila tingkat cacat melebihi 2%.
22. Supervisor QC mengeskalasikan laporan kepada Manajer QC apabila tingkat cacat papan retur maupun lot internal terdampak melebihi 5% sesuai SOP-QC-015.
23. Supervisor QC meninjau FRM-QC-04 dan data riwayat lot untuk menetapkan pilihan disposisi sesuai SOP-QC-011.
24. Supervisor QC menetapkan disposisi rework atau scrap (wajib dengan pengesahan akhir Manajer QC apabila tingkat cacat > 5%) dan mencatatnya pada FRM-QC-04.
25. Supervisor QC menerbitkan FRM-QC-03 Permintaan Rework apabila disposisi yang ditetapkan adalah rework dan diizinkan oleh spesifikasi kontrak pelanggan.
26. Teknisi Rework melaksanakan pengerjaan ulang papan retur sesuai FRM-QC-03 dan WI-RWK-01, diikuti pemeriksaan ulang 100% oleh Operator AOI dan Inspektur QC.
27. Supervisor QC mengajukan permohonan konsesi kepada Manajer QC apabila papan diusulkan untuk rilis dengan konsesi, dan Manajer QC mencatat persetujuan atau penolakan pada FRM-QC-04.
28. Supervisor QC melaksanakan pemusnahan apabila disposisi ditetapkan scrap dengan cara merusak fisik papan secara mekanis agar tidak dapat digunakan kembali, membuangnya ke wadah limbah scrap terkunci, serta mencatatnya pada FRM-QC-06 Berita Acara Pemusnahan Scrap dan FRM-QC-04.

### 5.5 Jawaban kepada Pelanggan dan Tindak Lanjut

29. Manajer QC menyampaikan jawaban tertulis resmi kepada pelanggan berisi hasil penelusuran, kesimpulan verifikasi, tindakan korektif, serta keputusan disposisi dalam batas waktu maksimal 5 hari kerja.
30. Supervisor QC memberitahu Bagian Produksi dan Bagian Maintenance mengenai jenis cacat yang terbukti terjadi pada papan retur.
31. Bagian Produksi dan Bagian Maintenance memeriksa proses dan komponen mesin yang berkaitan dengan jenis cacat tersebut sesuai SOP-MNT-016.
32. Supervisor QC mencatat hasil analisis akar masalah dan tindakan korektif pada FRM-QC-04.
33. Manajer QC menutup formulir FRM-QC-04 setelah jawaban resmi terkirim kepada pelanggan dan seluruh tindakan korektif selesai diverifikasi.

## 6. Kriteria dan Ambang

**Rumus tingkat cacat** (mengacu pada praktik umum industri):

**Tingkat cacat (%) = (Jumlah papan cacat ÷ Jumlah papan yang diinspeksi) × 100%**

**Ambang batas pengendalian mutu dan layanan pelanggan:**

| Kondisi / Parameter | Ketentuan dan Tindakan Wajib |
|---|---|
| Tingkat cacat > 2% | Tahan (hold) lot internal terdampak, pasang FRM-QC-02, dan tempatkan di Area Karantina QC |
| Tingkat cacat > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015; disposisi wajib disahkan Manajer QC |
| Verifikasi manual | 5% dari papan retur yang lolos pemindaian AOI sesuai SOP-QC-014 |
| Verifikasi AOI harian | Setiap hari pukul 07.00 menggunakan papan referensi sesuai SOP-QC-012 |
| Cacat tidak terkonfirmasi | Keluhan dicatat berstatus "tidak terbukti" pada FRM-QC-04 |
| Batas waktu tanggapan awal pelanggan | Maksimal 1 hari kerja sejak keluhan diterima |
| Batas waktu jawaban resmi dan NCR pelanggan | Maksimal 5 hari kerja sejak keluhan diterima (atau sejak papan retur tiba di KDM) |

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
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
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