---
SOP-QC-008
Penanganan Cacat Jenis Spurious Copper
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara pemastian, pengklasifikasian, pelaporan, dan penetapan disposisi papan kosong (bare board) yang memiliki cacat jenis spurious_copper di PT Karya Daya Mikroelektronika (KDM).

## 2. Ruang Lingkup

Prosedur ini berlaku untuk setiap temuan cacat spurious_copper pada papan kosong yang terdeteksi melalui AOI (Automated Optical Inspection, inspeksi optik otomatis) maupun verifikasi manual. Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Teknisi Rework, Manajer QC, serta koordinasi dengan Bagian Produksi dan Bagian Maintenance.

Jenis cacat lainnya diatur dalam SOP penanganan cacat masing-masing, sedangkan teknis pengerjaan ulang (rework) papan diatur dalam WI-RWK-01.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| spurious_copper | Sisa tembaga yang berdiri sendiri di area non-konduktor papan yang seharusnya kosong (padanan istilah umum industri: tembaga sisa atau tembaga berlebih). |
| Penyebab umum | Proses etsa (etching) yang tidak tuntas atau kontaminasi pada permukaan papan saat proses pelapisan dan etsa. |
| Dampak umum | Berpotensi membentuk jembatan penghantar ke jalur terdekat sehingga mengganggu isolasi dan menyebabkan hubungan pendek (short). |
| Papan cacat | Papan dengan format ID B-000123 yang memiliki satu atau lebih cacat nyata. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot (format LOT-YYMMDD-NN), dikalikan 100%. |
| Verifikasi manual | Pemeriksaan visual oleh Inspektur QC terhadap kandidat cacat AOI maupun sampel papan yang lolos AOI. |
| Hold | Status lot yang ditahan sementara di area karantina dan dilarang berpindah ke proses berikutnya. |
| Konsesi | Persetujuan tertulis Manajer QC untuk merilis lot atau papan yang tidak memenuhi kriteria standar. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |

## 4. Tanggung Jawab

| Jabatan / Bagian | Tanggung jawab |
|---|---|
| Operator AOI | Mencatat papan kandidat cacat spurious_copper, mencatat hasil cacat nyata pada FRM-QC-01, menghitung tingkat cacat lot, dan menahan lot yang melewati ambang batas. |
| Inspektur QC | Memastikan kandidat cacat AOI, melakukan verifikasi manual atas sampel papan lolos AOI dengan acuan DOC-ENG-01 dan WI-QC-01, dan mencatat hasilnya pada FRM-QC-01. |
| Supervisor QC | Menerima laporan lot hold, menerbitkan FRM-QC-04 (NCR), berkoordinasi dengan Bagian Produksi dan Maintenance, menetapkan disposisi rework atau scrap, serta menerbitkan FRM-QC-03. |
| Teknisi Rework | Menerima FRM-QC-03 dan melaksanakan pengerjaan ulang sesuai WI-RWK-01 apabila diizinkan spesifikasi pelanggan. |
| Manajer QC | Menerima eskalasi lot dengan tingkat cacat berlebih, menyetujui atau menolak rilis dengan konsesi, dan menutup FRM-QC-04. |
| Bagian Produksi dan Maintenance | Memeriksa proses etsa (etching), sumber kontaminasi, dan mesin pada lini etching berdasarkan laporan ketidaksesuaian dari QC. |

## 5. Prosedur

### 5.1 Verifikasi Cacat Spurious Copper

1. Operator AOI menyerahkan papan yang ditandai AOI sebagai kandidat cacat spurious_copper kepada Inspektur QC untuk dipastikan sebagai cacat nyata sesuai SOP-QC-013.
2. Operator AOI mencatat setiap papan yang terkonfirmasi memiliki spurious_copper, yaitu ID papan (format B-000123) dan jenis cacat "spurious_copper", pada FRM-QC-01 Laporan Inspeksi Lot.
3. Operator AOI menulis tingkat keparahan "Mayor" di samping jenis cacat spurious_copper pada FRM-QC-01.
4. Inspektur QC memilih secara acak sebanyak 5% dari papan yang dinyatakan lolos AOI untuk diverifikasi secara manual sesuai SOP-QC-014.
5. Inspektur QC memeriksa seluruh area non-konduktor pada papan sampel untuk mendeteksi tembaga sisa dengan mencocokkan batas area kosong terhadap DOC-ENG-01 (Gerber File dan Gambar Kerja) serta WI-QC-01.
6. Inspektur QC mencatat setiap temuan spurious_copper beserta tingkat keparahan "Mayor" pada FRM-QC-01.

### 5.2 Penilaian Lot

7. Operator AOI menghitung tingkat cacat lot menggunakan rumus pada Bagian 6 dan mencatat hasilnya pada FRM-QC-01.
8. Operator AOI menyatakan lot lolos apabila tingkat cacat lot tidak melebihi 2%, memisahkan unit papan individual yang memiliki spurious_copper ke wadah unit cacat, dan menyerahkan papan lolos ke tahap produksi berikutnya.
9. Operator AOI menahan (hold) lot apabila tingkat cacat lot melebihi 2% dan menulis status "hold" pada FRM-QC-01.
10. Operator AOI mengisi FRM-QC-02 Tag Karantina, menempelkannya pada lot hold, dan memindahkan lot ke area karantina QC sesuai SOP-QC-010.
11. Operator AOI melaporkan lot hold kepada Supervisor QC pada shift yang sama.
12. Supervisor QC mengeskalasikan lot kepada Manajer QC apabila tingkat cacat lot melebihi 5% sesuai SOP-QC-015.

### 5.3 Pelaporan dan Disposisi

13. Supervisor QC menerbitkan FRM-QC-04 (NCR) untuk lot hold dengan mencantumkan jenis cacat spurious_copper, tingkat keparahan Mayor, dan dugaan penyebab sesuai Bagian 3.
14. Supervisor QC memberitahu Bagian Produksi dan Bagian Maintenance untuk memeriksa proses etsa (etching), potensi kontaminasi, serta mesin lini etching sesuai SOP-MNT-016.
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
| spurious_copper | Mayor |

spurious_copper merupakan satu-satunya jenis cacat pada kategori tingkat keparahan Mayor (lihat SOP-QC-002).

**Ambang batas dan tindakan wajib:**

| Kondisi | Tindakan Wajib |
|---|---|
| Papan lolos pemindaian AOI | Verifikasi manual secara acak sebesar 5% dari populasi lolos AOI |
| Tingkat cacat lot ≤ 2% | Lot lolos ke tahap berikutnya; unit papan dengan spurious_copper dipisahkan untuk didisposisi |
| Tingkat cacat lot > 2% | Lot ditahan (hold), pasang FRM-QC-02, dan terbitkan FRM-QC-04 |
| Tingkat cacat lot > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |

**Pengaruh tingkat keparahan Mayor terhadap disposisi:**

Karena spurious_copper termasuk cacat Mayor yang berisiko mengganggu isolasi antarkonduktor, unit maupun lot bercacat spurious_copper diprioritaskan untuk pengerjaan ulang (**rework**) berupa pembersihan tembaga sisa sesuai WI-RWK-01 apabila diizinkan spesifikasi kontrak pelanggan, atau disetujui untuk **rilis dengan konsesi** oleh Manajer QC apabila posisi dan ukuran tembaga sisa tidak melanggar jarak isolasi minimum pada WI-QC-01. Unit yang tembaga sisanya tidak dapat dibersihkan tanpa merusak substrat atau jalur wajib ditetapkan **scrap**.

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