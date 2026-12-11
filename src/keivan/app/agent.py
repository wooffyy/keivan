import asyncio, json, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from keivan.app.rag import clean, retrieve, format_context, _llm, LLM_MODEL, SYSTEM_PROMPT

ROUTER_PROMPT = SYSTEM_PROMPT + """
Kamu punya tool: search_docs (isi SOP dan prosedur), get_recent_inspections,
count_defects_by_type, get_board_result (data inspeksi).
Pilih tool sesuai pertanyaan, boleh lebih dari satu. "KONTEKS" di aturan di
atas berarti hasil tool. Untuk data inspeksi, sebut nama tool sebagai sumber,
contoh (data: count_defects_by_type).
Pertanyaan di luar topik: tolak singkat tanpa memanggil tool.
Jika tool data inspeksi mengembalikan pesan tidak ditemukan, sampaikan
pesan itu apa adanya (contoh: "Papan B-9999 tidak ditemukan di data
inspeksi."), bukan kalimat tentang dokumen.
Saat menyebut pengecualian atau syarat, pertahankan siapa yang berwenang,
dokumen acuan (misalnya WI-...), dan kata "dan"/"atau" persis seperti di
konteks; jangan menggabungkan atau menyederhanakan syarat.
"""

SEARCH_TOOL = {"type": "function", "function": {
    "name": "search_docs",
    "description": "Cari isi SOP/prosedur QC PCB KDM (tanggung jawab, prosedur, ambang, jadwal).",
    "parameters": {
        "type": "object",
        "properties": {"query": {"type": "string"}},
        "required": ["query"]
    }
}}

SERVER = StdioServerParameters(command=sys.executable, args=["-m", "keivan.mcp_server.server"])

def _docs(query: str) -> str:
    return format_context(retrieve(query))

async def ask(query: str, session, tools: list, history: list[dict] | None = None):
    msgs = [{"role": "system", "content": ROUTER_PROMPT}]
    if history:
        msgs.extend(
            {"role": m["role"], "content": m["content"]}
            for m in history[-6:]
            if m.get("role") in {"user", "assistant"} and m.get("content")
        )
    msgs.append({"role": "user", "content": query})
    used: list[str] = []
    images: list[str] = []

    for _ in range(4):
        m = _llm.chat.completions.create(
            model=LLM_MODEL, temperature=0, messages=msgs, tools=tools
        ).choices[0].message
        if not m.tool_calls:
            return clean(m.content), used, images
        msgs.append(
            {
                "role": "assistant",
                "content": m.content or "",
                "tool_calls": [
                    {
                        "id": c.id,
                        "type": "function",
                        "function": {"name": c.function.name, "arguments": c.function.arguments},
                    }
                    for c in m.tool_calls
                ],
            }
        )
        for c in m.tool_calls:
            args = json.loads(c.function.arguments or "{}")
            used.append(c.function.name)
            if c.function.name == "search_docs":
                out = _docs(args["query"])
            else:
                res = await session.call_tool(c.function.name, args)
                out = res.content[0].text if res.content else ""
                if c.function.name == "get_board_result" and out:
                    try:
                        parsed = json.loads(out)
                        img_file = (parsed.get("inspeksi") or {}).get("image_file", "")
                        if img_file and img_file not in images:
                            images.append(img_file)
                    except json.JSONDecodeError:
                        pass
            msgs.append({"role": "tool", "tool_call_id": c.id, "content": out})
    return "Batas langkah tercapai.", used, images

async def ask_once(query: str, history: list[dict] | None = None):
    async with stdio_client(SERVER) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            return await ask(query, s, await _tools(s), history=history)

async def _tools(s):
    return [SEARCH_TOOL] + [{"type": "function", "function": {
        "name": t.name, "description": t.description,
        "parameters": t.input_schema}} for t in (await s.list_tools()).tools]

async def run(questions: list[str]):
    async with stdio_client(SERVER) as (r, w):
        async with ClientSession(r, w) as client_session:
            await client_session.initialize()
            tools = await _tools(client_session)

            for q in questions:
                text, used = await ask(q, client_session, tools)
                print(f"\n=== {q}\n[tool: {used}]\n{text}")
                await asyncio.sleep(10)

if __name__ == "__main__":
    asyncio.run(run([
        #"Berapa temuan short dalam 3 hari terakhir, dan apa tindakannya?",
        "Bagaimana hasil inspeksi papan B-9999?",
        #"Berikan resep nasi goreng.",
    ]))