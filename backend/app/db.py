# backend/app/db.py
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from typing import List, Dict, Any

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://postgres:password@db:5432/postgres')

_conn = None

def init_db():
    global _conn
    _conn = psycopg2.connect(DATABASE_URL)
    cur = _conn.cursor()
    # Enable pgvector extension if available
    try:
        cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
    except Exception:
        # extension may not be available in some images
        pass
    cur.execute('''
    CREATE TABLE IF NOT EXISTS papers (
        id SERIAL PRIMARY KEY,
        pmcid TEXT,
        title TEXT,
        abstract TEXT,
        authors TEXT,
        year INT,
        doi TEXT,
        embedding vector(1536)
    );
    ''')
    _conn.commit()

def insert_paper(metadata: dict, embedding: List[float]):
    cur = _conn.cursor()
    # psycopg2 will adapt Python lists to SQL arrays; pgvector accepts arrays for vector
    cur.execute(
        "INSERT INTO papers (pmcid, title, abstract, authors, year, doi, embedding) VALUES (%s,%s,%s,%s,%s,%s,%s) RETURNING id",
        (metadata.get('pmcid'), metadata.get('title'), metadata.get('abstract'), metadata.get('authors'), metadata.get('year'), metadata.get('doi'), embedding)
    )
    pid = cur.fetchone()[0]
    _conn.commit()
    return pid

def get_papers(limit=20):
    cur = _conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id, pmcid, title, abstract, authors, year FROM papers ORDER BY id DESC LIMIT %s", (limit,))
    rows = cur.fetchall()
    return rows

def get_paper_by_id(paper_id:int):
    cur = _conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id, pmcid, title, abstract, authors, year, doi FROM papers WHERE id=%s", (paper_id,))
    return cur.fetchone()

def search_similar_by_embedding(query_embedding, limit=10):
    cur = _conn.cursor(cursor_factory=RealDictCursor)
    # Use pgvector cosine distance operator <#> (or <=> depending on pgvector version) — use <#> as placeholder
    try:
        cur.execute("SELECT id, pmcid, title, abstract, authors, year FROM papers ORDER BY embedding <#> %s LIMIT %s", (query_embedding, limit))
    except Exception:
        # fallback: try operator <=> if different pgvector version
        cur.execute("SELECT id, pmcid, title, abstract, authors, year FROM papers ORDER BY embedding <=> %s LIMIT %s", (query_embedding, limit))
    return cur.fetchall()

def search_by_text(query_text: str, limit=10):
    # This wrapper expects caller to transform text->embedding externally; we'll keep simple: attempt to import embeddings locally
    from app.embeddings import get_embedding
    emb = get_embedding(query_text)
    return search_similar_by_embedding(emb, limit=limit)
