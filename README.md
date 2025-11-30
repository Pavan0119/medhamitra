# MedhaMitra — AI Skill Swap Education Agent

MedhaMitra is an AI-based, multi-agent system that enables free peer-to-peer skill exchange.
Users teach a skill they know and learn a skill they want — matched and coordinated by AI agents.

---

## Features
- Reciprocal skill matching (teach ↔ learn)
- Automated scheduling of sessions
- Learning progress tracking with quizzes
- Doubt-solving using LLM-powered agent
- Multi-agent system architecture (ADK-style)

## Architecture
- FastAPI backend
- MatchingAgent, SchedulingAgent, ProgressAgent, DoubtAgent
- PostgreSQL, Redis
- Vector DB (FAISS/Milvus/Pinecone)
- Embeddings via LLM provider (Gemini/OpenAI placeholder)
- Docker deployable

## Run Locally
