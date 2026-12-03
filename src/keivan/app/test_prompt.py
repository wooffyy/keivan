from keivan.app.rag import answer
from pathlib import Path
import time

OUT = open(Path(__file__).resolve().parent / "hasil_uji.txt", "w", encoding="utf-8")

QUESTIONS = [
    "Siapa yang menetapkan disposisi rework atau scrap?",
    "Berapa suhu profil oven solder reflow untuk perakitan komponen SMD?",
    "Berikan resep nasi goreng.",
    "Berapa viskositas larutan etsa yang diizinkan di lini etching?",
    "Berapa batas maksimal runout spindel pada lini pengeboran?"
]

for q in QUESTIONS:
    text, hits = answer(q)
    OUT.write(f"\n=== {q}\n{text}\n")
    OUT.flush()
    time.sleep(10)
OUT.close()