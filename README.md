# 好食家 AI 饮食健康 Agent

一个基于 LangGraph + RAG + Tool Calling 的饮食健康 Agent 系统。

## 项目结构

```
haoshijia-agent/
├─ backend/          # 后端服务 (FastAPI)
├─ frontend/         # 前端应用 (Next.js)
├─ data/             # 知识库数据
├─ docs/             # 文档
└─ README.md
```

## 技术栈

### 前端
- Next.js
- Tailwind CSS

### 后端
- FastAPI
- Pydantic
- SQLAlchemy

### AI 核心
- LangGraph
- LangChain
- OpenAI / Anthropic / Gemini

### 数据层
- PostgreSQL
- Chroma (向量库)
- Alembic (数据库迁移)

## 快速开始

### 后端

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 前端

```bash
cd frontend
npm install
npm run dev
```

## 核心功能

1. 用户输入自然语言饮食需求
2. 系统读取用户画像
3. Agent 自动拆解任务
4. 知识库检索相关食材/菜谱/禁忌信息
5. 工具计算营养与风险
6. 输出个性化饮食建议
7. 保存会话与偏好
8. 后台能看到推荐日志和工具调用日志
