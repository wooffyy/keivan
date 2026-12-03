---
SOP-QC-013
Penanganan Deteksi Palsu AOI
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara memastikan status kandidat cacat hasil pemindaian AOI (Automated Optical Inspection, inspeksi optik otomatis) sebagai cacat nyata atau deteksi palsu (false call), pencatatannya pada FRM-QC-01, serta tindak lanjut apabila tingkat false call melampaui batas toleransi di PT Karya Daya Mikroelektronika (KDM).

## 2. Ruang Lingkup

Prosedur ini berlaku untuk seluruh unit papan kosong (bare board) yang ditandai oleh mesin AOI sebagai kandidat cacat selama inspeksi lot. Prosedur ini berbeda dengan verifikasi manual secara sampling atas papan yang lolos AOI yang diatur dalam SOP-QC-014. Prosedur ini melibatkan Operator AOI, Inspektur QC, Supervisor QC, Manajer QC, Operator Produksi, serta Bagian Maintenance.

Pemeriksaan visual kandidat cacat dilaksanakan di stasiun verifikasi QC menggunakan alat bantu berupa lampu pembesar berlampu (illuminated magnifier) dan mikroskop stereo inspeksi dengan pencahayaan terarah.

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| Kandidat cacat | Papan kosong atau titik koordinat pada papan yang ditandai oleh mesin AOI sebagai dugaan cacat. |
| Cacat nyata | Kandidat cacat yang terbukti menyimpang dari kriteria penerimaan setelah diperiksa secara visual oleh Inspektur QC. |
| False call (deteksi palsu) | Kandidat cacat yang terbukti memenuhi kriteria penerimaan (bukan cacat) setelah diperiksa secara visual oleh Inspektur QC. |
| Papan cacat | Papan dengan format ID B-000123 yang memiliki satu atau lebih cacat nyata. |
| Tingkat cacat | Persentase jumlah papan cacat nyata dibagi jumlah seluruh papan yang diinspeksi dalam satu lot (format LOT-YYMMDD-NN), dikalikan 100%. |
| Tingkat false call | Persentase jumlah papan berstatus false call dibagi jumlah seluruh papan yang diinspeksi dalam satu lot, dikalikan 100%. |
| Verifikasi manual | Pemeriksaan visual oleh Inspektur QC menggunakan alat bantu optik untuk memastikan status kandidat cacat maupun sampel papan lolos AOI. |
| Jenis cacat | Enam kategori cacat resmi KDM: missing_hole, mouse_bite, open_circuit, short, spur, dan spurious_copper. |

## 4. Tanggung Jawab

| Jabatan / Bagian | Tanggung jawab |
|---|---|
| Operator AOI | Mencatat papan kandidat cacat pada FRM-QC-01, menyerahkan papan ke Inspektur QC, menghitung tingkat cacat hanya dari cacat nyata, menghitung tingkat false call, serta menahan lot yang melewati ambang batas. |
| Inspektur QC | Memeriksa kandidat cacat menggunakan lampu pembesar berlampu atau mikroskop stereo, menetapkan status cacat nyata atau false call sesuai WI-QC-01, dan mencatat hasilnya pada FRM-QC-01. |
| Supervisor QC | Menyelesaikan perbedaan penilaian kandidat cacat, menerima laporan lot hold dan data false call berlebih, mengeskalasikan lot, serta berkoordinasi dengan Bagian Maintenance. |
| Manajer QC | Menerima eskalasi apabila tingkat cacat nyata lot melebihi 5% sesuai SOP-QC-015. |
| Operator Produksi | Menerima papan berstatus false call yang telah dikembalikan ke kelompok papan lolos pada lot berstatus lolos untuk diproses ke Lini Solder Mask dan Surface Finish. |
| Bagian Maintenance | Memeriksa sistem optik, pencahayaan, dan parameter sensitivitas program mesin AOI apabila tingkat false call melebihi 10%, serta mencatat perbaikannya pada FRM-MNT-03. |

## 5. Prosedur

### 5.1 Pencatatan dan Pemindahan Kandidat Cacat

1. Operator AOI mencatat setiap papan yang ditandai oleh mesin AOI, yaitu ID papan (format B-000123) dan dugaan jenis cacat dari mesin, pada FRM-QC-01 Laporan Inspeksi Lot dengan keterangan awal "kandidat cacat".
2. Operator AOI memisahkan papan kandidat cacat ke baki pemastian dan menyerahkannya kepada Inspektur QC bersama FRM-QC-01.

### 5.2 Pemastian Status Kandidat Cacat

3. Inspektur QC memeriksa papan kandidat cacat secara visual tepat pada koordinat lokasi yang ditandai oleh layar AOI menggunakan lampu pembesar berlampu atau mikroskop stereo inspeksi.
4. Inspektur QC membandingkan kondisi fisik titik temuan dengan dugaan jenis cacat dari AOI berdasarkan kriteria penerimaan pada WI-QC-01 serta rancangan produk pada DOC-ENG-01 (Gerber File, Drill File, dan Gambar Kerja).
5. Inspektur QC menetapkan hasil pemastian sebagai cacat nyata atau false call.
6. Inspektur QC menulis keterangan "false call" pada kolom hasil pemastian di FRM-QC-01 di samping ID papan apabila kandidat terbukti bukan cacat.
7. Inspektur QC menulis nama jenis cacat persis (missing_hole, mouse_bite, open_circuit, short, spur, atau spurious_copper) beserta tingkat keparahannya pada FRM-QC-01 apabila kandidat terbukti sebagai cacat nyata.
8. Supervisor QC memeriksa langsung papan menggunakan mikroskop stereo inspeksi sesuai WI-QC-01 dan menetapkan keputusan akhir apabila terjadi perbedaan penilaian antara Operator AOI dan Inspektur QC.

### 5.3 Perhitungan Tingkat Cacat dan Pelaporan

9. Operator AOI menghitung jumlah papan cacat lot hanya berdasarkan unit yang terkonfirmasi memiliki cacat nyata (papan berstatus false call tidak dihitung sebagai papan cacat).
10. Operator AOI menghitung tingkat cacat lot menggunakan rumus pada Bagian 6 dan menulis hasilnya pada FRM-QC-01.
11. Operator AOI menahan (hold) lot apabila tingkat cacat nyata lot melebihi 2%, memasang FRM-QC-02 Tag Karantina, dan memindahkan lot ke Area Karantina QC sesuai SOP-QC-010.
12. Supervisor QC mengeskalasikan lot kepada Manajer QC apabila tingkat cacat nyata lot melebihi 5% sesuai SOP-QC-015.
13. Operator AOI menghitung jumlah papan false call serta persentase tingkat false call lot menggunakan rumus pada Bagian 6, lalu menulis hasilnya pada FRM-QC-01.
14. Operator AOI menyerahkan FRM-QC-01 beserta rekap data false call kepada Supervisor QC pada shift yang sama apabila lot berstatus hold atau tingkat false call melebihi ambang batas.

### 5.4 Tindak Lanjut False Call

15. Operator AOI dan Supervisor QC membandingkan persentase tingkat false call lot terhadap ambang batas maksimal sebesar 10% pada Bagian 6.
16. Supervisor QC menghentikan sementara pemindaian lot berikutnya pada mesin AOI terkait apabila tingkat false call lot melebihi 10%, memerintahkan Operator AOI membersihkan lensa optik luar serta area pencahayaan, dan meminta Bagian Maintenance memeriksa kalibrasi sensor serta parameter toleransi program mesin dengan pencatatan pada FRM-MNT-03.
17. Operator AOI mengembalikan papan yang telah dipastikan berstatus false call ke dalam kelompok papan lolos AOI pada lot tersebut untuk dilanjutkan ke Lini Solder Mask dan Surface Finish apabila lot secara keseluruhan berstatus lolos (tingkat cacat ≤ 2%).

## 6. Kriteria dan Ambang

**Rumus perhitungan:**

- **Tingkat cacat (%) = (Jumlah papan cacat nyata ÷ Jumlah papan yang diinspeksi) × 100%**
- **Tingkat false call (%) = (Jumlah papan false call ÷ Jumlah papan yang diinspeksi) × 100%**

**Ketentuan hasil pemastian kandidat cacat:**

| Hasil Pemastian | Pencatatan pada FRM-QC-01 | Pengaruh pada Tingkat Cacat | Perlakuan Fisik Papan |
|---|---|---|---|
| Cacat nyata | Nama jenis cacat persis dan tingkat keparahan | Dihitung sebagai papan cacat | Dipisahkan ke wadah unit cacat (bila lot ≤ 2%) atau ikut dikarantina (bila lot > 2%) |
| False call | Keterangan "false call" | Tidak dihitung sebagai papan cacat | Dikembalikan ke kelompok papan lolos AOI dalam lot tersebut |

**Tingkat keparahan cacat nyata:**

| Tingkat Keparahan | Jenis Cacat |
|---|---|
| Kritis | open_circuit, short, missing_hole |
| Mayor | spurious_copper |
| Minor | mouse_bite, spur |

**Ambang batas dan tindakan wajib:**

| Kondisi | Tindakan Wajib |
|---|---|
| Tingkat cacat nyata lot > 2% | Lot ditahan (hold), pasang FRM-QC-02, dan pindahkan ke Area Karantina QC |
| Tingkat cacat nyata lot > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |
| Tingkat false call lot ≤ 10% | Inspeksi lot dapat dilanjutkan secara normal |
| Tingkat false call lot > 10% | Hentikan sementara pemindaian berikutnya, bersihkan optik, dan lakukan evaluasi kalibrasi/parameter mesin AOI oleh Maintenance (FRM-MNT-03) |
| Papan lolos pemindaian AOI | Verifikasi manual secara acak sebesar 5% sesuai SOP-QC-014 |

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-002 Klasifikasi Tingkat Keparahan Cacat
- SOP-QC-009 Pelaporan Hasil Inspeksi Lot
- SOP-QC-010 Karantina Lot Cacat
- SOP-QC-014 Verifikasi Manual dengan Sampling
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
- DOC-ENG-01 Paket Data Teknis Papan (Gerber, Drill File, Gambar Kerja)
- WI-QC-01 Instruksi Kerja Kriteria Penerimaan Visual Bare Board
- FRM-QC-01 Laporan Inspeksi Lot
- FRM-QC-02 Tag Karantina
- FRM-MNT-03 Catatan Perbaikan dan Tindakan Korektif Mesin

## 8. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2 Desember 2026 | Penerbitan awal | Supervisor QC |