# backend/app/ingest.py
import csv
import io
from fastapi import UploadFile
from typing import Dict
from .embeddings import get_embedding
from .db import insert_paper
from .neo4j_client import write_paper_to_neo4j

async def ingest_csv(file: UploadFile) -> int:
    """
    Reads uploaded CSV (expects header columns like title, abstract, pmcid, authors, year, doi).
    For each row: compute embedding, insert into Postgres, write a Paper node to Neo4j.
    Returns number of rows ingested.
    """
    content = await file.read()
    s = content.decode('utf-8', errors='replace')
    reader = csv.DictReader(io.StringIO(s))
    count = 0
    for row in reader:
        metadata = {
            'pmcid': row.get('pmcid') or row.get('PMCID') or row.get('pmid'),
            'title': row.get('title') or row.get('Title') or row.get('article_title'),
            'abstract': row.get('abstract') or row.get('Abstract') or row.get('summary'),
            'authors': row.get('authors') or row.get('Authors'),
            'year': int(row.get('year')) if row.get('year') and row.get('year').isdigit() else None,
            'doi': row.get('doi') or row.get('DOI'),
        }
        text_for_emb = (metadata.get('title') or '') + "\n" + (metadata.get('abstract') or '')
        emb = get_embedding(text_for_emb)
        pid = insert_paper(metadata, emb)
        # write minimal info to Neo4j
        try:
            write_paper_to_neo4j(pid, metadata)
        except Exception as e:
            print("Neo4j write failed:", e)
        count += 1
    return count
