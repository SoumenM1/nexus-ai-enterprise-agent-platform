# NexusAI — Enterprise Agent Platform

A production-oriented reference implementation for an AI knowledge assistant. Includes Next.js, FastAPI, PostgreSQL/pgvector, Redis, Groq-compatible chat, document ingestion/RAG, JWT auth, agent routing, MCP tool server, analytics, migrations, tests and Docker Compose.

> This is a deployable foundation, not a security-certified production system. Before real customer data: configure HTTPS, secrets, backups, observability, rate limits/WAF, malware scanning, tenant isolation review, load tests and a security assessment.

## Quick start (Docker)
1. Copy `.env.example` to `.env`; set `JWT_SECRET` and `GROQ_API_KEY`.
2. `docker compose up --build`
3. Frontend: http://localhost:3000 · API docs: http://localhost:8000/docs · MCP: http://localhost:8100
4. Register at `/login`, then upload `.txt` or `.md` files in Knowledge. Ask questions in Chat.

Groq is optional for local smoke tests: without a key, chat returns a clearly labelled deterministic fallback. For semantic RAG set `EMBEDDING_MODEL` (default sentence-transformers/all-MiniLM-L6-v2); first startup downloads the model. Set `RAG_ENABLED=false` to disable document retrieval.

## Local without Docker
- Python 3.11+, PostgreSQL 16+ with pgvector, Redis 7+, Node 20+.
- `cd backend && python -m venv .venv && .venv\Scripts\activate` (PowerShell) then `pip install -r requirements.txt`.
- Copy root `.env.example` to `backend/.env`; set database credentials and secrets. Run `alembic upgrade head`, then `uvicorn app.main:app --reload`.
- `cd frontend && npm install`; create `.env.local` with `NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1`; run `npm run dev`.
- Optional MCP server: `cd mcp-server && pip install -r requirements.txt && python server.py`.

## API
- `POST /api/v1/auth/register`, `/login`, `GET /auth/me`
- `POST /api/v1/chat`, `GET /chat/conversations`, `GET /chat/conversations/{id}`
- `POST /api/v1/documents` (multipart), `GET /documents`, `DELETE /documents/{id}`
- `GET /api/v1/agents`, `POST /api/v1/agents/run`
- `GET /api/v1/analytics/overview`, `GET /health`

All application endpoints except register/login/health require `Authorization: Bearer <token>`.

## Architecture
Browser → Next.js → FastAPI → JWT/auth + services → PostgreSQL/pgvector; Redis is available for caching/queue expansion. Chat service optionally retrieves user-owned document chunks, routes a task through the agent graph, and calls Groq. The MCP server exposes safe sample business tools over Streamable HTTP. The sample action tools are intentionally read-only/demo operations; add approval and least-privilege policies before enabling write actions.

## Tests
`cd backend && pytest` (unit/API tests use SQLite and mocked LLM). Integration tests against PostgreSQL/Groq should be added in the deployment pipeline.
