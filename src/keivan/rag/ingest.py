import re
import time
import uuid
from pathlib import Path
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams
from sentence_transformers import SentenceTransformer

MODEL_NAME = "intfloat/multilingual-e5-small"
USE_E5_PREFIX = "e5" in MODEL_NAME.lower()

COLLECTION_NAME = "kdm_sop"
ROOT_DIR = Path(__file__).resolve().parents[3]
DOCS_DIR = ROOT_DIR / "docs_corpus"
DB_PATH = ROOT_DIR / "qdrant_local_db"

def parse_header(raw_text: str) -> tuple[dict, str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw_text.strip(), flags=re.DOTALL)
    if not match:
        raise ValueError("format header not found")

    header_block, body = match.group(1), match.group(2).strip()
    lines = [line.strip() for line in header_block.splitlines() if line.strip()]

    metadata = {
        "kode": lines[0] if len(lines) > 0 else "",
        "judul": lines[1] if len(lines) > 1 else "",
        "perusahaan": lines[2] if len(lines) > 2 else "",
        "versi": lines[3].replace("versi", "").strip() if len(lines) > 3 else "",
    }

    return metadata, body

def chunk_sop(metadata: dict, body: str) -> list[dict]:
    SKIP_SECTIONS = ("Riwayat Revisi", "Dokumen dan Formulir Terkait")
    chunks = []
    h2_sections = re.split(r"(?m)^##\s+", body)

    for sections in h2_sections:
        section = sections.strip()
        if not section:
            continue

        lines = section.splitlines()
        h2_title = lines[0].strip()
        if any (s in h2_title for s in SKIP_SECTIONS):
            continue
        h2_content = "\n".join(lines[1:]).strip()

        if h2_title.startswith("5.") and re.search(r"(?m)^###\s+", h2_content):
            h3_sections = re.split(r"(?m)^###\s+", h2_content)
            
            for sub in h3_sections:
                sub = sub.strip()
                if not sub:
                    continue

                sub_lines = sub.splitlines()
                h3_title = sub_lines[0].strip()
                sub_content = "\n".join(sub_lines[1:]).strip()
                if not sub_content:
                    continue

                part = f"{h2_title} > {h3_title}"
                chunks.append(build_chunk_record(metadata, part, sub_content))
        else:
            if h2_content:
                chunks.append(build_chunk_record(metadata, h2_title, h2_content))

    return chunks

def build_chunk_record(metadata: dict, part: str, content: str) -> dict:
    prefixed_text = f"{metadata['judul']} - {part}\n\n{content}"
    text_to_embed = f"passage: {prefixed_text}" if USE_E5_PREFIX else prefixed_text

    return {
        "embed_text": text_to_embed,
        "payload": {
            "kode": metadata['kode'],
            "judul": metadata['judul'],
            "bagian": part,
            "text": prefixed_text
        },
    } 

def ingest_seq(dir: Path = DOCS_DIR):
    md_files = sorted(dir.glob("*.md"))
    if not md_files:
        raise FileNotFoundError(f"No md files in: {dir}")

    print(f"Loading embedding model: {MODEL_NAME}...")

    model = SentenceTransformer(MODEL_NAME)
    vector_size = model.get_embedding_dimension()

    client = QdrantClient(path=str(DB_PATH))
    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(COLLECTION_NAME)

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE)
    )

    start_time = time.perf_counter()
    all_chunks = []

    for file_path in md_files:
        raw_text = file_path.read_text(encoding="utf-8")
        metadata, body = parse_header(raw_text)
        file_chunks = chunk_sop(metadata, body)
        all_chunks.extend(file_chunks)

    texts = [chunk["embed_text"] for chunk in all_chunks]
    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)

    points = [
        PointStruct(
            id = str(uuid.uuid4()),
            vector = vec.tolist(),
            payload = chunk["payload"]
        )
        for chunk, vec in zip(all_chunks, embeddings)
    ]

    client.upsert(collection_name=COLLECTION_NAME, points=points)
    elapsed = time.perf_counter() - start_time 
    cps = len(all_chunks) / elapsed if elapsed > 0 else 0.0

    print(f"{len(md_files)} files ({len(all_chunks)} chunks) ingestion done in {elapsed:.2f} sec ({cps:.2f} chunks/sec).")
    print("Points count in Qdrant:", client.count(COLLECTION_NAME).count)
    client.close()

if __name__== "__main__":
    ingest_seq() 
