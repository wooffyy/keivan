import re
import os
import atexit
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
from keivan.rag.ingest import MODEL_NAME, USE_E5_PREFIX, COLLECTION_NAME

load_dotenv()

ROOT_DIR = Path(__file__).resolve().parents[3]
DB_PATH = ROOT_DIR / "qdrant_local_db"

_model = SentenceTransformer(MODEL_NAME)
_qdrant = QdrantClient(path=str(DB_PATH))
atexit.register(_qdrant.close)
_llm = Groq(api_key=os.environ["GROQ_API_KEY"])
LLM_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
Kamu asisten QC untuk korpus SOP KDM, perusahaan fiktif untuk demo.
Jawab HANYA dari KONTEKS yang diberikan. Jangan pakai pengetahuan luar.
Setiap klaim diikuti sumbernya: [KODE | bagian].
Format sitasi WAJIB persis seperti label konteks, contoh:
[SOP-QC-011 | 4. Tanggung Jawab]. Jangan menyingkat atau memakai nomor
bagian saja. Jika sumber berbeda soal siapa yang memutuskan atau
menetapkan, sebutkan perbedaannya.
Jika konteks tidak memuat jawabannya, jawab satu kalimat: "Informasi tersebut tidak
ditemukan dalam dokumen yang tersedia." 
Jika pertanyaan di luar topik inspeksi PCB atau SOP KDM, tolak singkat.
Jika konteks saling bertentangan, sebutkan kedua sumber dan jangan memilih. 
Jangan mengarang angka, nama, atau nomor formulir.
"""
def format_context(hits: str) -> str:
    return "\n\n".join(
        f"[{h.payload['kode']} | {h.payload['bagian']}]\n{h.payload['text']}"
        for h in hits
    )

def clean(text: str) -> str:
    text = (text.replace("\u2011", "-").replace("\u2010", "-")
                .replace("\u202f", " ").replace("\u00a0", " ")
                .replace("【", "[").replace("】", "]"))
    return re.sub(r"\[\s*([^\[\]|]+?)\s*\|\s*([^\[\]]+?)\s*\]", r"[\1 | \2]", text)

def retrieve(query: str, k: int = 6):
    q = f"query: {query}" if USE_E5_PREFIX else query
    vec = _model.encode(q, normalize_embeddings=True).tolist()
    return _qdrant.query_points(collection_name=COLLECTION_NAME, query=vec, limit=k).points

def answer(query: str, system_prompt: str = SYSTEM_PROMPT):
    hits = retrieve(query)
    context = format_context(hits)

    response = _llm.chat.completions.create(
        model=LLM_MODEL,
        temperature=0,
        messages=[
            {'role': "system", 'content': system_prompt},
            {'role': "user", 'content': f"KONTEKS: \n{context}\n\nPERTANYAAN: {query}"}
        ],
    )

    text = response.choices[0].message.content
    text = clean(response.choices[0].message.content)
    
    return text, hits