# backend/app/embeddings.py
import os
from groq import Groq
from typing import List

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# 初始化 client
client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

def get_embedding(text: str) -> List[float]:
    """
    產生向量嵌入（Embedding）
    若有設定 GROQ_API_KEY，則使用 Groq Embedding API
    若沒有，則使用簡單 hash-based dummy embedding（開發測試用）
    """
    if client:
        try:
            # Groq 支援的 embedding 模型（示例）
            response = client.embeddings.create(
                model="llama3-8b-embedding",
                input=text
            )
            return response.data[0].embedding
        except Exception as e:
            print("⚠️ Groq Embedding 失敗，使用 fallback:", str(e))

    # fallback - 測試用假 embedding
    import hashlib
    h = hashlib.sha256(text.encode("utf-8")).digest()
    vec = []
    idx = 0
    while len(vec) < 1536:
        chunk = hashlib.sha256(h + idx.to_bytes(4, "little")).digest()
        for b in chunk:
            vec.append((b / 255.0) * 2 - 1)
            if len(vec) >= 1536:
                break
        idx += 1
    return vec
