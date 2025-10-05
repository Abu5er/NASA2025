nasa-bio-dashboard/
├── backend/
│ ├── app/
│ │ ├── main.py # FastAPI 啟動
│ │ ├── ingest.py # CSV 上傳與處理
│ │ ├── db.py # Postgres + pgvector helper
│ │ ├── models.py # Pydantic models
│ │ ├── embeddings.py # Embedding wrapper (可替換實作)
│ │ ├── qa.py # QA / RAG endpoints
│ │ └── neo4j_client.py # Neo4j 寫入/查詢簡化
│ ├── Dockerfile
│ └── requirements.txt
├── frontend/
│ ├── package.json
│ ├── index.html
│ ├── src/
│ │ ├── main.jsx
│ │ ├── App.jsx
│ │ ├── components/
│ │ │ ├── SearchBar.jsx
│ │ │ ├── ResultsList.jsx
│ │ │ └── PaperDetail.jsx
│ │ └── styles.css
│ └── vite.config.js
├── docker-compose.yml
└── README.md