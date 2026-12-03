---
SOP-QC-009
Pelaporan Hasil Inspeksi Lot
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara pengisian FRM-QC-01 Laporan Inspeksi Lot, penulisan standar kode ID papan dan ID lot, serta pengelolaan arsip hasil inspeksi di PT Karya Daya Mikroelektronika (KDM).

## 2. Ruang Lingkup

Prosedur ini berlaku untuk setiap lot papan kosong (bare board) yang diinspeksi menggunakan mesin AOI (Automated Optical Inspection, inspeksi optik otomatis) dan verifikasi manual di Bagian QC. Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Manajer QC, serta koordinasi dengan Bagian Produksi apabila terjadi ketidaksesuaian identitas lot.

Selain kolom data cacat utama pada Bagian 6, formulir FRM-QC-01 memuat bagian informasi administratif (tanggal inspeksi, shift kerja, identitas mesin AOI, jumlah kandidat cacat, jumlah false call) serta kolom pengesahan tanda tangan pelaksana dan pemeriksa.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| FRM-QC-01 | Formulir Laporan Inspeksi Lot. Satu lembar formulir digunakan untuk mencatat hasil inspeksi satu lot secara menyeluruh. |
| ID papan | Kode unik setiap unit papan kosong dengan format B-000123 (awalan huruf B diikuti enam digit nomor seri unit). |
| ID lot | Kode unik kelompok produksi dengan format LOT-YYMMDD-NN, yaitu YYMMDD menyatakan dua digit tahun, bulan, dan tanggal, sedangkan NN menyatakan dua digit nomor urut lot (01–99) pada tanggal tersebut. |
| Papan cacat | Papan kosong yang memiliki satu atau lebih cacat nyata setelah melalui pemastian kandidat cacat. |
| Tingkat cacat | Persentase jumlah papan cacat dibagi jumlah seluruh papan yang diinspeksi dalam satu lot, dikalikan 100%. |
| Verifikasi manual | Pemeriksaan visual oleh Inspektur QC terhadap sampel papan yang dinyatakan lolos oleh mesin AOI. |
| Hold | Status lot yang ditahan sementara di area karantina dan dilarang berpindah ke tahap produksi berikutnya. |
| Jenis cacat | Enam kategori cacat resmi KDM: missing_hole, mouse_bite, open_circuit, short, spur, dan spurious_copper. |

## 4. Tanggung Jawab

| Jabatan | Tanggung jawab |
|---|---|
| Operator AOI | Membuka FRM-QC-01, memverifikasi format ID lot dan ID papan, mencatat hasil pemindaian AOI serta jumlah false call, menghitung tingkat cacat lot, dan menetapkan status awal lot. |
| Inspektur QC | Mencatat ID papan sampel verifikasi manual, jenis cacat temuan, serta tingkat keparahannya pada FRM-QC-01. |
| Supervisor QC | Memeriksa dan mengesahkan FRM-QC-01 pada akhir shift, menindaklanjuti ketidaksesuaian ID lot bersama Bagian Produksi, serta menerbitkan FRM-QC-04 (NCR) untuk lot hold. |
| Manajer QC | Menerima eskalasi laporan lot dengan tingkat cacat lebih dari 5% dan meninjau ketidaksesuaian yang dieskalasikan. |

## 5. Prosedur

### 5.1 Pembukaan Formulir

1. Operator AOI membuka satu lembar formulir FRM-QC-01 baru untuk setiap lot yang masuk ke stasiun inspeksi dan mengisi data tanggal inspeksi, shift kerja, serta nomor mesin AOI.
2. Operator AOI menulis ID lot pada FRM-QC-01 sesuai format LOT-YYMMDD-NN (contoh: LOT-261202-01).
3. Operator AOI memeriksa kesesuaian penulisan ID lot dengan format standar sebelum pemindaian dimulai; apabila ID lot tidak sesuai format atau tidak terbaca, Operator AOI menunda inspeksi dan melapor kepada Supervisor QC untuk diperbaiki bersama Supervisor Produksi.

### 5.2 Pencatatan Hasil AOI

4. Operator AOI menyerahkan papan kandidat cacat hasil pemindaian AOI kepada Inspektur QC untuk dipastikan sebagai cacat nyata atau false call sesuai SOP-QC-013.
5. Operator AOI menulis ID papan yang terkonfirmasi bercacat nyata pada FRM-QC-01 sesuai format B-000123.
6. Operator AOI menulis nama jenis cacat di samping ID papan dengan penulisan persis sesuai daftar pada Bagian 3.
7. Operator AOI menulis tingkat keparahan (Kritis, Mayor, atau Minor) di samping setiap jenis cacat sesuai tabel pada Bagian 6.
8. Operator AOI mencatat total jumlah papan yang diinspeksi, jumlah papan bercacat nyata, dan jumlah false call lot pada FRM-QC-01.
9. Operator AOI menghitung tingkat cacat lot menggunakan rumus pada Bagian 6 dan menulis hasilnya pada FRM-QC-01.

### 5.3 Pencatatan Verifikasi Manual

10. Inspektur QC memilih secara acak sebanyak 5% dari populasi papan yang lolos pemindaian AOI sesuai SOP-QC-014.
11. Inspektur QC menulis seluruh ID papan sampel yang diperiksa pada kolom verifikasi manual di FRM-QC-01.
12. Inspektur QC menulis keterangan "tidak ada cacat" di samping ID papan sampel yang bebas cacat, atau menulis nama jenis cacat persis beserta tingkat keparahannya apabila ditemukan cacat.

### 5.4 Status Lot, Pengarsipan, dan Koreksi Data

13. Operator AOI menulis status "lolos" pada FRM-QC-01 apabila tingkat cacat lot tidak melebihi 2%, atau menulis status "hold" apabila tingkat cacat lot melebihi 2%.
14. Operator AOI mengisi FRM-QC-02 Tag Karantina dan memasangnya pada lot berstatus hold sesuai SOP-QC-010.
15. Operator AOI segera menyerahkan FRM-QC-01 lot berstatus hold kepada Supervisor QC pada shift yang sama.
16. Supervisor QC mengeskalasikan lot kepada Manajer QC apabila tingkat cacat lot melebihi 5% sesuai SOP-QC-015.
17. Supervisor QC menerbitkan FRM-QC-04 Laporan Ketidaksesuaian (NCR) untuk lot hold dengan mengacu pada data FRM-QC-01.
18. Operator AOI menyerahkan FRM-QC-01 lot berstatus lolos kepada Supervisor QC pada akhir shift untuk diperiksa, ditandatangani, dan disimpan dalam arsip rekaman mutu Bagian QC selama minimal 2 tahun.
19. Operator AOI atau Inspektur QC melakukan koreksi kesalahan pencatatan pada FRM-QC-01 dengan mencoret tulisan yang salah menggunakan satu garis lurus (tanpa menghapus atau menimpa dengan cairan koreksi), menulis data yang benar di sebelahnya, serta membubuhkan paraf dan tanggal koreksi.

## 6. Kriteria dan Ambang

**Format penulisan kode identitas:**

| Objek | Format Standar | Contoh Penulisan | Keterangan |
|---|---|---|---|
| Papan | B-000123 | B-000123 | Awalan "B-" diikuti 6 digit nomor seri unit |
| Lot | LOT-YYMMDD-NN | LOT-261202-01 | "LOT-", tanggal produksi (YYMMDD), dan 2 digit urut lot (NN) |

**Isi minimum formulir FRM-QC-01:**

- Informasi administrasi: tanggal inspeksi, shift kerja, identitas mesin AOI, dan ID lot.
- Rincian hasil AOI: ID papan bercacat nyata, jenis cacat, tingkat keparahan, jumlah papan diinspeksi, jumlah papan cacat, jumlah false call, dan persentase tingkat cacat lot.
- Rincian verifikasi manual: daftar ID papan sampel, temuan jenis cacat atau keterangan "tidak ada cacat", dan tingkat keparahan.
- Keputusan dan pengesahan: status lot ("lolos" atau "hold") serta tanda tangan Operator AOI, Inspektur QC, dan Supervisor QC.

**Rumus tingkat cacat lot** (mengacu pada praktik umum industri):

**Tingkat cacat (%) = (Jumlah papan cacat ÷ Jumlah papan yang diinspeksi) × 100%**

**Tingkat keparahan cacat:**

| Tingkat Keparahan | Jenis Cacat |
|---|---|
| Kritis | open_circuit, short, missing_hole |
| Mayor | spurious_copper |
| Minor | mouse_bite, spur |

**Ambang batas dan tindakan pelaporan:**

| Kondisi | Tindakan Wajib |
|---|---|
| Papan lolos pemindaian AOI | Verifikasi manual secara acak sebesar 5% dari populasi lolos AOI |
| Tingkat cacat lot ≤ 2% | Tulis status "lolos" pada FRM-QC-01 dan arsipkan setelah disahkan Supervisor QC |
| Tingkat cacat lot > 2% | Tulis status "hold" pada FRM-QC-01, pasang FRM-QC-02, dan terbitkan FRM-QC-04 |
| Tingkat cacat lot > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-002 Klasifikasi Tingkat Keparahan Cacat
- SOP-QC-010 Karantina Lot Cacat
- SOP-QC-013 Penanganan Deteksi Palsu AOI
- SOP-QC-014 Verifikasi Manual dengan Sampling
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
- FRM-QC-01 Laporan Inspeksi Lot
- FRM-QC-02 Tag Karantina
- FRM-QC-04 Laporan Ketidaksesuaian (NCR)

## 8. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2 Desember 2026 | Penerbitan awal | Supervisor QC |