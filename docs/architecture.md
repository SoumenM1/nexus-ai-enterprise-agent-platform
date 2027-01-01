# Architecture

- Next.js App Router provides login and workspace screens.
- FastAPI exposes versioned REST endpoints; bearer JWT identifies a user.
- SQLAlchemy persists users, conversations, messages, documents and chunks.
- Ingestion extracts text from supported files, chunks it, embeds with Sentence Transformers and stores vectors as JSON in the baseline schema. Retrieval currently computes cosine similarity in application memory after loading only the authenticated user's chunks. This is suitable for a small demo, not a large corpus. Replace with pgvector `VECTOR` columns and indexed cosine search before scale.
- LangGraph routes knowledge, analytics and action intents. Knowledge invokes Groq and uses retrieved context. Analytics/action are safe stubs until governed data/tools are connected.
- MCP server exposes fictional read-only sample tools over Streamable HTTP.
- Redis is provisioned for future caching/background jobs; current requests are synchronous.
