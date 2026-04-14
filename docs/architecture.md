# 系统架构

## 整体架构

好食家 AI 饮食健康 Agent 采用前后端分离架构：

- **前端**: Next.js + Tailwind CSS
- **后端**: FastAPI + SQLAlchemy + Pydantic
- **AI 核心**: LangGraph + LangChain + RAG
- **数据层**: PostgreSQL + Chroma
