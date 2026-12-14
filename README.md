<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo.svg">
    <img src="assets/logo.svg" width="360" alt="KEIVAN">
  </picture>
</p>

<h1 align="center">KEIVAN</h1>

<p align="center">
  <strong>Asisten Quality Control (QC) PCB Berbasis AIoT — Automated Optical Inspection (AOI), MCP &amp; SOP RAG</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/UI-Reflex-6E56CF?style=flat-square" alt="Reflex UI">
  <img src="https://img.shields.io/badge/Vision-YOLO26n-E5484D?style=flat-square" alt="YOLO26n">
  <img src="https://img.shields.io/badge/Protocol-FastMCP-2E7D32?style=flat-square" alt="FastMCP">
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
</p>

---

## Deskripsi Aplikasi

**KEIVAN** adalah sistem asisten inspeksi kualitas (*Automated Optical Inspection* / AOI) untuk papan sirkuit cetak (PCB) yang mengintegrasikan deteksi cacat visual berbasis **YOLO26n** dengan basis pengetahuan prosedur standar operasional (**SOP**) dari perusahaan fiktif bernama PT Karya Daya Mikroelektronika (PT KDM) melalui arsitektur **Model Context Protocol (MCP)** dan **Retrieval-Augmented Generation (RAG)**.

Aplikasi ini dirancang untuk membantu operator dan *QC Engineer* memverifikasi cacat fisik PCB secara otomatis sekaligus menelusuri riwayat produksi serta aturan disposisi (*rework*, *scrap*, *hold lot*) berbasis bukti data aktual dan sitasi dokumen resmi tanpa halusinasi.

---

## Arsitektur & Alur Kerja Sistem

```mermaid
flowchart TD
    User(["Operator / QC Engineer<br/>(Browser UI - Reflex)"])

    subgraph Frontend ["Frontend Layer (qc_ui/)"]
        AOITab["Tab Inspeksi AOI<br/>Batch Upload & Carousel"]
        ChatTab["Tab Chat Asisten<br/>Prompt & Bukti Visual"]
        State["Reflex State & Event Handler<br/>(qc_ui/state.py)"]
    end

    subgraph Vision ["Vision Pipeline (Subprocess)"]
        YOLO["YOLO26n Inference<br/>(detect_to_db.py)"]
        ImgStore[("Local Image Storage<br/>uploaded_files/ & assets/")]
    end

    subgraph AgentLayer ["Orchestration & Reasoning (src/keivan/)"]
        Agent["LLM Agent Orchestrator<br/>Groq API (agent.py)"]
        MCP["FastMCP Server<br/>(mcp_server/server.py)"]
        RAG["SOP Knowledge Retriever<br/>(search_docs)"]
    end

    subgraph Storage ["Persistent Data"]
        SQLite[("inspeksi.sqlite<br/>Tabel: inspeksi & cacat")]
        SOPDocs[("Dokumen SOP QC KDM<br/>(SOP-ETL / SOP-DRL / SOP-QC)")]
    end

    User -->|1. Unggah Foto PCB| AOITab
    AOITab --> State
    State -->|2. Jalankan Deteksi| YOLO
    YOLO -->|3. Simpan Bounding Box| ImgStore
    YOLO -->|4. Insert Log & Koordinat Cacat| SQLite
    YOLO -->|5. Kembalikan Ringkasan| State

    User -->|6. Ajukan Pertanyaan QC| ChatTab
    ChatTab --> State
    State -->|7. Kirim Prompt & Riwayat| Agent
    Agent <-->|8a. Tool Calling Read-Only| MCP
    MCP <-->|Query Data Inspeksi| SQLite
    Agent <-->|8b. Retrieval Klausul SOP| RAG
    RAG <-->|Cari Referensi| SOPDocs
    Agent -->|9. Jawaban + Sitasi + Gambar| State
    State --> ChatTab
```

### Ringkasan Alur Kerja

1. **Persepsi Visual (`src/keivan/vision/detect_to_db.py`):** Saat foto PCB diunggah lewat tab **Inspeksi AOI**, aplikasi menjalankannya di subprocess terpisah menggunakan **YOLO26n** (`models/best.pt`) untuk mendeteksi 6 kelas cacat (`missing_hole`, `mouse_bite`, `open_circuit`, `short`, `spur`, `spurious_copper`), merender gambar ber-*bounding box*, dan menyimpannya ke `inspeksi.sqlite`.
2. **Akses Data Terstruktur via MCP (`src/keivan/mcp_server/server.py`):** Server **FastMCP** mengekspos tool *read-only* (`get_recent_inspections`, `count_defects_by_type`, `get_board_result`) agar LLM membaca data inspeksi secara presisi tanpa menulis kueri SQL mentah.
3. **Penalaran Prosedur via RAG (`src/keivan/app/agent.py`):** Untuk pertanyaan standar penerimaan atau tindakan perbaikan, agen memanggil `search_docs` guna mengambil potongan klausul dokumen **SOP QC KDM** yang relevan.
4. **Transparansi Sumber & Anti-Halusinasi (`qc_ui/state.py`):** Setiap respons menyertakan metadata tool MCP yang dijalankan, kode dokumen sumber (`SOP-...` / `inspeksi.sqlite`), foto bukti deteksi PCB, serta menolak mengarang jawaban jika data tidak ditemukan.

---

## Struktur Proyek

```text
keivan/
├── assets/                     # Logo & screenshot hasil demo (logo.png, demo_*.png)
├── models/                     # Bobot model terlatih YOLO26n (best.pt)
├── qc_ui/                      # Antarmuka web & state management (Reflex)
│   ├── aoi_view.py             # Komponen upload batch, loading, & carousel deteksi
│   ├── chat_view.py            # Komponen percakapan, markdown, & bukti gambar
│   ├── qc_ui.py                # Entrypoint utama aplikasi Reflex
│   ├── sidebar.py              # Navigasi tab Chat & Inspeksi AOI
│   └── state.py                # State, event handler, & integrasi subprocess
├── src/keivan/
│   ├── app/agent.py            # Orchestrator LLM (Groq), MCP client, & RAG search
│   ├── db/schema.sql           # Skema SQLite (tabel inspeksi & cacat)
│   ├── mcp_server/server.py    # FastMCP server untuk query inspeksi.sqlite
│   └── vision/detect_to_db.py  # Pipeline inferensi YOLO26n & penyimpanan lokal
├── .env.example                # Template konfigurasi environment variable
├── pyproject.toml              # Definisi proyek & dependensi utama
├── requirements.txt            # Daftar dependensi Python
└── README.md                   # Dokumentasi proyek
```

---

## Prasyarat & Instalasi

- **Python** 3.11 atau lebih baru
- **[`uv`](https://docs.astral.sh/uv/)** package manager (atau `pip`)
- **API Key Groq** dari [Groq Console](https://console.groq.com/)

### Langkah Instalasi

1. **Clone repositori dan masuk ke direktori proyek:**
   ```bash
   git clone <URL_REPOSITORI_GITHUB>
   cd keivan
   ```

2. **Install dependensi proyek:**
   ```bash
   uv sync
   ```
   *(Alternatif menggunakan `pip`: aktifkan virtual environment lalu jalankan `pip install -r requirements.txt`)*

3. **Siapkan konfigurasi environment variable:**
   Salin `.env.example` menjadi `.env`, lalu masukkan `GROQ_API_KEY` milik Anda:
   ```bash
   cp .env.example .env
   ```
   Isi file `.env`:
   ```env
   GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

---

## Cara Menggunakan Aplikasi

1. **Jalankan server aplikasi web Reflex:**
   ```bash
   uv run reflex run
   ```
2. Buka browser dan akses alamat **`http://localhost:3000`**.
3. **Alur 1 — Menjalankan Inspeksi AOI Baru:**
   - Pilih menu **Inspeksi AOI** pada panel navigasi kiri.
   - Klik kartu **Mulai Inspeksi**, pilih satu atau beberapa foto PCB sekaligus, lalu tunggu proses deteksi YOLO26n selesai.
   - Tinjau setiap hasil deteksi menggunakan tombol panah kiri/kanan pada carousel, lalu klik **Tanya di Chat** untuk langsung memeriksa rekomendasi SOP papan tersebut.
4. **Alur 2 — Konsultasi Data Inspeksi & SOP via Chat:**
   - Pilih menu **Chat** pada panel navigasi kiri.
   - Ajukan pertanyaan seputar riwayat inspeksi, rekap cacat, atau tindakan korektif sesuai SOP QC KDM.

---

## Hasil Uji Coba (3 Skenario Demo)

### 1. Inspeksi AOI Batch & Deteksi Cacat YOLO26n
Pengguna mengunggah beberapa foto PCB sekaligus melalui tab **Inspeksi AOI**. Model YOLO26n mendeteksi koordinat serta kelas cacat pada masing-masing papan, menyimpannya ke `inspeksi.sqlite`, dan menampilkannya dalam carousel interaktif.

<p align="center">
  <img src="assets/demo_1_aoi.png" width="820" alt="Demo Skenario 1 - Inspeksi AOI Batch">
</p>

### 2. Integrasi MCP + RAG dengan Bukti Sumber & Visual
Pengguna menanyakan riwayat atau detail inspeksi papan beserta tindakan disposisinya. Agen memanggil tool MCP (`get_board_result` / `get_recent_inspections`) untuk membaca `inspeksi.sqlite` dan `search_docs` untuk mengambil klausul SOP, lengkap dengan foto bukti deteksi dan footer sumber di bawah jawaban.

<p align="center">
  <img src="assets/demo_2_mcp_rag.png" width="820" alt="Demo Skenario 2 - Integrasi MCP dan RAG">
</p>

### 3. Penanganan Kasus Data atau Informasi Tidak Tersedia
Pengguna menanyakan nomor papan yang tidak tercatat di database (`B-999999`) atau prosedur di luar cakupan dokumen SOP. Sistem melakukan pengecekan ke SQLite/dokumen terlebih dahulu dan menyampaikan secara eksplisit bahwa data tidak ditemukan tanpa mengarang jawaban.

<p align="center">
  <img src="assets/demo_3_not_found.png" width="820" alt="Demo Skenario 3 - Data Tidak Tersedia">
</p>