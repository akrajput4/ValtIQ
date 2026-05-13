# 🔐 VaultIQ
### Enterprise Document Intelligence, Per Tenant

VaultIQ is a production-grade, multi-tenant Retrieval-Augmented Generation (RAG) 
platform that lets organizations upload, index, and semantically query their private 
documents — fully isolated per tenant — powered by state-of-the-art LLMs.

Built to showcase real-world backend architecture: microservices, async workers, 
dynamic database routing, and vector search — all containerized with Docker.

---

## 🏗️ Architecture

- **User Service** — tenant provisioning, user management, JWT auth
- **RAG Service** — document upload, semantic retrieval, LLM answer generation
- **Celery Workers** — async chunking, embedding, pgvector storage
- **Nginx** — API gateway routing both services
- **Central DB** — PostgreSQL storing tenants, users, db_url mappings
- **Tenant DBs** — isolated PostgreSQL + pgvector per tenant

---

## ✨ Features

- 🏢 **Multi-tenancy** — dedicated PostgreSQL DB per tenant, zero data leakage
- ⚡ **Async ingestion** — Celery workers handle chunking and embedding non-blocking
- 🔍 **Hybrid search** — dense (pgvector) + sparse (BM25) with RRF re-ranking
- 📄 **Cited answers** — every LLM response references exact source page/chunk
- 📊 **RAG evaluation** — faithfulness and relevancy scoring via RAGAs
- 🔐 **JWT auth** — secure per-tenant authentication with role support
- 🛠️ **Auto-provisioning** — new tenant DB created and migrated on signup
- 🐳 **Fully dockerized** — one `docker-compose up` starts everything

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (async, Python 3.11+) |
| RAG Framework | LlamaIndex |
| LLM | Claude Sonnet / GPT-4o |
| Embeddings | text-embedding-3-small |
| Vector Store | PostgreSQL + pgvector |
| Async Queue | Celery + Redis |
| Auth | JWT (FastAPI-Users) |
| Evaluation | RAGAs |
| Frontend | React + TailwindCSS |
| Gateway | Nginx |
| Containers | Docker + Docker Compose |

---

## 📁 Project Structure
