---
SOP-MNT-016
Perawatan Rutin Lini Etching dan Pengeboran
PT Karya Daya Mikroelektronika (KDM)
versi 1.0
---

## 1. Tujuan

Prosedur ini mengatur tata cara perawatan rutin lini etching dan lini pengeboran serta tindakan korektif Bagian Maintenance apabila Bagian QC melaporkan cacat berulang di PT Karya Daya Mikroelektronika (KDM). Prosedur ini bertujuan menjaga kestabilan parameter mesin agar cacat proses etsa dan pengeboran tidak berulang.

## 2. Ruang Lingkup

Prosedur ini berlaku untuk seluruh mesin pada lini etching dan lini pengeboran papan kosong (bare board) di KDM. Prosedur ini melibatkan Bagian Produksi (Operator Produksi dan Supervisor Produksi), Bagian QC (Operator AOI, Inspektur QC, Supervisor QC, dan Manajer QC), serta Bagian Maintenance (Teknisi Maintenance dan Supervisor Maintenance).

Prosedur ini mencakup:
- pelaksanaan perawatan rutin terjadwal pada kedua lini;
- pemeriksaan dan perbaikan mesin oleh Bagian Maintenance saat terjadi cacat berulang;
- verifikasi hasil perbaikan mesin oleh Bagian QC sebelum lini kembali beroperasi penuh.

Prosedur ini tidak mengatur penetapan disposisi lot tertahan (lihat SOP-QC-011) maupun perawatan lini pemotongan tepi atau depaneling (lihat SOP-MNT-017).

## 3. Definisi

| Istilah | Arti |
|---|---|
| KDM | PT Karya Daya Mikroelektronika. |
| Etching | Proses etsa kimiawi untuk melarutkan lapisan tembaga yang tidak dilindungi resist sehingga terbentuk pola jalur konduktor. |
| Pengeboran | Proses pembuatan lubang komponen dan lubang koneksi antarlapisan (via) pada papan kosong menggunakan mesin bor kecepatan tinggi. |
| AOI | Automated Optical Inspection, inspeksi visual optik otomatis oleh mesin pada papan kosong. |
| Cacat berulang | Kemunculan jenis cacat nyata yang sama pada ≥ 2 lot berstatus ditahan (hold) dalam 3 lot produksi berurutan atau dalam rentang waktu 7 hari kerja. |
| NCR | Laporan Ketidaksesuaian (Non-Conformance Report) yang dicatat pada FRM-QC-04. |
| Hold | Status lot yang ditahan sementara di Area Karantina QC dan dilarang berpindah ke tahap berikutnya. |

## 4. Tanggung Jawab

| Jabatan / Bagian | Tanggung jawab |
|---|---|
| Teknisi Maintenance | Melaksanakan perawatan rutin harian, mingguan, dan bulanan, memeriksa serta memperbaiki komponen mesin saat terjadi cacat berulang, dan mengisi FRM-MNT-01, FRM-MNT-02, serta FRM-MNT-03. |
| Supervisor Maintenance | Menyusun jadwal perawatan rutin, mengawasi pelaksanaan perawatan dan perbaikan mesin, memverifikasi kelengkapan catatan perawatan, dan menyerahkan laporan perbaikan kepada Supervisor QC. |
| Operator Produksi | Menghentikan pengoperasian mesin sesuai jadwal perawatan atau instruksi penghentian lini, serta menjalankan lot uji pertama setelah perawatan selesai. |
| Supervisor Produksi | Mengatur penjadwalan penghentian lini produksi bersama Supervisor Maintenance dan memastikan serah terima mesin berjalan aman. |
| Operator AOI | Menjalankan pemindaian AOI pada lot pertama setelah perawatan mesin dan mencatat hasilnya pada FRM-QC-01. |
| Inspektur QC | Memeriksa riwayat lot sebelumnya untuk menetapkan status cacat berulang serta melakukan verifikasi manual pada lot pertama setelah perawatan. |
| Supervisor QC | Mencatat cacat berulang pada FRM-QC-04 (NCR), mengirimkan FRM-QC-04 kepada Supervisor Maintenance, dan mengeskalasikan hasil verifikasi apabila tingkat cacat melebihi 5%. |
| Manajer QC | Menerima eskalasi dan menutup FRM-QC-04 setelah tindakan korektif mesin dinyatakan efektif. |

## 5. Prosedur

### 5.1 Perawatan Rutin Lini Etching

1. Operator Produksi dan Supervisor Produksi menghentikan operasi lini etching sesuai jadwal perawatan rutin pada tabel berikut:

| Interval | Jadwal Pelaksanaan | Fokus Kegiatan Perawatan |
|---|---|---|
| Harian | Awal shift pagi, pukul 07.00–07.30 | Pengecekan spray pressure, suhu larutan etsa, specific gravity atau pH larutan, serta pembersihan strainer kasar. |
| Mingguan | Setiap hari Sabtu, pukul 08.00–11.00 | Pembersihan menyeluruh spray nozzle dan manifold dari endapan garam tembaga (copper sludge) serta inspeksi jalur conveyor. |
| Bulanan | Sabtu minggu ke-4 setiap bulan | Penggantian filter cartridge kimia, kalibrasi sensor suhu dan sensor kontrol larutan, serta pemeriksaan mechanical seal pompa dan sistem scrubber uap. |

2. Teknisi Maintenance memeriksa dan merawat komponen utama lini etching sesuai daftar berikut:

| Komponen Mesin | Jenis Pemeriksaan dan Tindakan Perawatan |
|---|---|
| Spray nozzle dan manifold | Memastikan tidak ada lubang nozzle tersumbat, arah semprotan simetris, dan spray pressure merata di sisi atas maupun bawah papan. |
| Conveyor roller, shaft, dan drive gear | Memeriksa keausan permukaan roller, kelurusan shaft, dan kelancaran putaran gear agar tidak menggores lapisan resist atau tembaga. |
| Pompa sirkulasi dan filter kimia | Memeriksa kebocoran pada mechanical seal, tekanan kerja pompa, dan tingkat kejenuhan filter cartridge. |
| Heater, cooling coil, dan sensor kontrol | Memastikan respons pemanas dan pendingin stabil serta pembacaan sensor suhu dan pH/ORP sesuai alat ukur standar. |
| Rinse chamber dan air knife | Memastikan kebersihan nozzle pembilas dan tekanan udara air knife agar tidak tertinggal residu kimia penyebab over-etch. |

3. Teknisi Maintenance mencatat seluruh hasil pemeriksaan dan parameter operasional pada FRM-MNT-01 Checklist Perawatan Rutin Lini Etching yang diperiksa oleh Supervisor Maintenance.
4. Supervisor Maintenance menyerahkan kembali lini etching kepada Supervisor Produksi setelah seluruh pemeriksaan dinyatakan memenuhi batas teknis.

### 5.2 Perawatan Rutin Lini Pengeboran

1. Operator Produksi dan Supervisor Produksi menghentikan operasi lini pengeboran sesuai jadwal perawatan rutin pada tabel berikut:

| Interval | Jadwal Pelaksanaan | Fokus Kegiatan Perawatan |
|---|---|---|
| Harian | Awal shift pagi, pukul 07.00–07.30 | Pembersihan granite bed dan collet dari debu papan, pengecekan tekanan udara pneumatic, serta pengosongan penampung dust collector. |
| Mingguan | Setiap hari Sabtu, pukul 13.00–16.00 | Pembersihan mendalam collet chuck spindle dengan cairan pembersih khusus, pengecekan Automatic Tool Changer (ATC), dan inspeksi pressure foot. |
| Bulanan | Sabtu minggu ke-4 setiap bulan | Pengukuran spindle runout, pelumasan linear guideway dan ball screw sumbu X-Y-Z, serta kalibrasi broken drill sensor. |

2. Teknisi Maintenance memeriksa dan merawat komponen utama lini pengeboran sesuai daftar berikut:

| Komponen Mesin | Jenis Pemeriksaan dan Tindakan Perawatan |
|---|---|
| High-speed spindle dan collet | Memeriksa kebersihan celah collet, kekuatan clamping mata bor, suhu kerja spindle, dan spindle runout. |
| Automatic Tool Changer (ATC) dan tool magazine | Memeriksa ketepatan posisi gripper penjepit, sensor deteksi slot mata bor, dan kelancaran pergantian drill bit. |
| Pressure foot dan brush ring | Memeriksa kerataan permukaan penekan dan kondisi brush ring agar panel papan tidak bergeser saat penetrasi bor. |
| Linear guideway, ball screw (X-Y-Z), dan registration pin | Memeriksa kelancaran pergerakan sumbu, kondisi pelumas, dan keausan registration pin pengunci posisi papan. |
| Sistem vakum (dust collector) dan broken drill sensor | Memeriksa daya hisap debu pengeboran dan keakuratan sensor pendeteksi mata bor patah atau hilang. |

3. Teknisi Maintenance mencatat seluruh hasil pemeriksaan dan parameter operasional pada FRM-MNT-02 Checklist Perawatan Rutin Lini Pengeboran yang diperiksa oleh Supervisor Maintenance.
4. Supervisor Maintenance menyerahkan kembali lini pengeboran kepada Supervisor Produksi setelah seluruh pemeriksaan dinyatakan memenuhi batas teknis.

### 5.3 Penanganan Cacat Berulang

1. Inspektur QC memeriksa riwayat formulir FRM-QC-01 dan FRM-QC-04 dari lot sebelumnya setiap kali ditemukan lot berstatus hold akibat tingkat cacat melebihi 2%.
2. Inspektur QC menetapkan status cacat berulang apabila jenis cacat nyata yang sama tercatat muncul pada ≥ 2 lot hold dalam 3 lot berurutan atau dalam 7 hari kerja terakhir.
3. Supervisor QC mencatat temuan cacat berulang tersebut pada formulir FRM-QC-04 Laporan Ketidaksesuaian (NCR).
4. Supervisor QC mengirimkan salinan FRM-QC-04 kepada Supervisor Maintenance pada shift yang sama.
5. Supervisor Maintenance menentukan lini produksi asal masalah berdasarkan tabel hubungan jenis cacat pada Bagian 6.
6. Supervisor Produksi dan Operator Produksi menghentikan sementara pengoperasian lini asal yang terindikasi bermasalah.
7. Teknisi Maintenance memeriksa komponen mesin pada lini asal yang berkaitan langsung dengan jenis cacat yang dilaporkan.
8. Teknisi Maintenance melakukan penyetelan ulang, perbaikan, atau penggantian komponen mesin yang menyimpang dari batas toleransi teknis.
9. Teknisi Maintenance mencatat seluruh temuan penyimpangan dan tindakan perbaikan pada FRM-MNT-03 Catatan Perbaikan dan Tindakan Korektif Mesin.
10. Supervisor Maintenance meninjau dan menyerahkan salinan FRM-MNT-03 kepada Supervisor QC sebagai bukti penyelesaian perbaikan.

### 5.4 Verifikasi Hasil Perawatan

1. Operator Produksi menjalankan pemrosesan lot pertama pada lini yang baru selesai dirawat atau diperbaiki.
2. Operator AOI menjalankan pemindaian AOI pada seluruh papan dalam lot pertama tersebut sesuai SOP-QC-001.
3. Operator AOI mencatat hasil pemindaian AOI dan Inspektur QC mencatat hasil verifikasi manual sebesar 5% pada FRM-QC-01 Laporan Inspeksi Lot sesuai SOP-QC-014.
4. Inspektur QC melaporkan hasil verifikasi lot pertama kepada Supervisor QC.
5. Supervisor QC meneruskan laporan kepada Manajer QC apabila tingkat cacat lot melebihi 5% sesuai SOP-QC-015 dan meminta Bagian Maintenance melakukan pemeriksaan lanjutan.
6. Manajer QC menutup formulir FRM-QC-04 apabila tingkat cacat lot pertama berada pada batas ≤ 2% dan jenis cacat berulang tidak muncul kembali.

## 6. Kriteria dan Ambang

**Hubungan jenis cacat dengan lini asal pemeriksaan:**

| Jenis Cacat | Lini Asal yang Diperiksa | Penyebab Umum (Referensi) |
|---|---|---|
| missing_hole | Lini Pengeboran | Program bor tidak sesuai, mata bor hilang atau patah, atau kesalahan registrasi posisi. |
| open_circuit | Lini Etching | Proses etsa berlebih (over-etch), goresan mekanis, kontaminasi, atau cacat film pola. |
| short | Lini Etching | Proses etsa kurang tuntas (under-etch), sisa tembaga, atau jembatan material penghantar. |
| spur | Lini Etching | Proses etsa tidak tuntas atau cacat pada lapisan resist. |
| spurious_copper | Lini Etching | Proses etsa tidak tuntas atau kontaminasi permukaan saat proses kimia. |
| mouse_bite | Lini Etching dan Lini Pemotongan Tepi (CNC Routing / V-Scoring, lihat SOP-MNT-017) | Etsa tidak merata, cacat lapisan resist, atau pemotongan tepi papan yang kasar. |

**Tingkat keparahan cacat:** Kritis = open_circuit, short, missing_hole; Mayor = spurious_copper; Minor = mouse_bite, spur.

**Ambang batas pengendalian mutu terkait:**

| Kondisi | Tindakan Wajib |
|---|---|
| Tingkat cacat lot > 2% | Lot ditahan (hold); Inspektur QC memeriksa riwayat cacat berulang |
| Kemunculan jenis cacat sama ≥ 2 lot hold (dalam 3 lot berurutan atau 7 hari kerja) | Ditetapkan sebagai cacat berulang; terbitkan FRM-QC-04 ke Bagian Maintenance |
| Tingkat cacat lot > 5% | Eskalasi langsung kepada Manajer QC sesuai SOP-QC-015 |
| Verifikasi AOI harian | Setiap hari pukul 07.00 menggunakan papan referensi sesuai SOP-QC-012 |
| Verifikasi manual | 5% dari populasi papan yang lolos pemindaian AOI sesuai SOP-QC-014 |

**Parameter batas toleransi teknis mesin** (mengacu pada spesifikasi pabrikan mesin dan praktik umum industri manufaktur papan sirkuit cetak):

| Lini / Parameter Teknis | Batas Toleransi Operasional | Keterangan Pengukuran |
|---|---|---|
| Lini Etching — Suhu larutan etsa | 48°C – 52°C (toleransi ± 2°C) | Diukur pada tangki sirkulasi utama ruang etsa |
| Lini Etching — Spray pressure | 1,5 – 2,5 bar | Selisih tekanan semprot atas dan bawah maksimal 0,2 bar |
| Lini Etching — Specific gravity larutan etsa | 1,28 – 1,32 g/cm³ | Diukur sebelum operasi shift pagi dimulai |
| Lini Etching — Kecepatan conveyor | 1,5 – 3,0 m/menit | Disesuaikan dengan ketebalan lapisan tembaga papan |
| Lini Pengeboran — Spindle runout | Maksimal ≤ 10 μm (0,01 mm) | Diukur pada jarak 10 mm dari ujung collet |
| Lini Pengeboran — Tekanan udara pneumatic utama | 5,5 – 6,5 bar | Suplai sistem penjepit spindle dan pressure foot |
| Lini Pengeboran — Suhu spindle chiller | 20°C (toleransi ± 1°C) | Menjaga kestabilan dimensi poros spindle kecepatan tinggi |
| Lini Pengeboran — Daya hisap dust collector | Minimal -15 kPa | Diukur pada saluran hisap pressure foot |

## 7. Dokumen dan Formulir Terkait

- SOP-QC-001 Inspeksi Otomatis AOI Papan Kosong
- SOP-QC-011 Disposisi Rework, Scrap, Konsesi
- SOP-QC-012 Verifikasi Harian Mesin AOI
- SOP-QC-014 Verifikasi Manual dengan Sampling
- SOP-QC-015 Eskalasi Tingkat Cacat Berlebih
- SOP-MNT-017 Perawatan Rutin Lini Pemotongan Tepi (CNC Routing dan V-Scoring)
- FRM-QC-01 Laporan Inspeksi Lot
- FRM-QC-04 Laporan Ketidaksesuaian (NCR)
- FRM-MNT-01 Checklist Perawatan Rutin Lini Etching
- FRM-MNT-02 Checklist Perawatan Rutin Lini Pengeboran
- FRM-MNT-03 Catatan Perbaikan dan Tindakan Korektif Mesin

## 8. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2 Desember 2026 | Penerbitan awal | Supervisor Maintenance |