from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

MODEL_NAME = "intfloat/multilingual-e5-small"
USE_E5_PREFIX = "e5" in MODEL_NAME.lower()
COLLECTION_NAME = "kdm_sop"

TEST_QUERIES = [
    "Siapa yang menetapkan disposisi rework atau scrap?",
    "Apa arti NN pada ID lot?",
    "Kapan jadwal perawatan mingguan lini etching dan komponen apa saja yang diperiksa?",
    "Berapa batas maksimal false call mesin AOI dan apa tindakannya jika terlampaui?",
    "Bagaimana aturan pencatatan jika satu papan memiliki lebih dari satu cacat?",
    "Berapa suhu profil oven solder reflow untuk perakitan komponen SMD?",
]


def run_retrieval_check():
    model = SentenceTransformer(MODEL_NAME)
    client = QdrantClient(path="./qdrant_local_db")

    for idx, raw_query in enumerate(TEST_QUERIES, start=1):
        query_text = f"query: {raw_query}" if USE_E5_PREFIX else raw_query
        query_vec = model.encode(query_text, normalize_embeddings=True).tolist()

        results = client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_vec,
            limit=6,
        ).points

        print("=" * 80)
        print(f"Q{idx}: {raw_query}")
        print("-" * 80)
        for rank, hit in enumerate(results, start=1):
            p = hit.payload
            snippet = p["text"].replace("\n", " ")[:180]
            print(f"  #{rank} [Score: {hit.score:.4f}] {p['kode']} | {p['bagian']}")
            print(f"      {snippet}...")
        print()


if __name__ == "__main__":
    run_retrieval_check()