# backend/app/qa.py
from typing import Dict, Any
from .embeddings import get_embedding
from .db import search_similar_by_embedding
from groq import Groq
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

def generate_answer_with_groq(prompt: str) -> str:
    if not client:
        raise RuntimeError("❌ GROQ_API_KEY not set")

    response = client.chat.completions.create(
        model="llama3-70b-8192",  # 或其他支援 chat 的模型
        messages=[
            {"role": "system", "content": "You are an expert summarizer of NASA bioscience publications."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.0,
        max_tokens=500
    )
    return response.choices[0].message["content"].strip()

def answer_question(question: str, top_k: int = 5) -> Dict[str, Any]:
    q_emb = get_embedding(question)
    results = search_similar_by_embedding(q_emb, limit=top_k)
    contexts = []
    source_ids = []
    for r in results:
        src_id = r["id"]
        source_ids.append(src_id)
        snippet = (r.get("abstract") or "")[:1000]
        contexts.append(f"Title: {r.get('title')}\nAbstract: {snippet}\nID:{src_id}")

    combined_context = "\n\n---\n\n".join(contexts)
    prompt = (
        f"Answer the question based only on the following documents. "
        f"Provide a concise summary (3–6 sentences) and include which paper IDs support your answer.\n\n"
        f"Question: {question}\n\nContext:\n{combined_context}\n\nAnswer:"
    )

    try:
        if client:
            answer_text = generate_answer_with_groq(prompt)
        else:
            raise RuntimeError("No GROQ_API_KEY")
    except Exception as e:
        answer_text = f"(示例回覆 - 無法呼叫 Groq)\n\n{' '.join(contexts[:2])}"

    return {"answer": answer_text, "sources": source_ids}
