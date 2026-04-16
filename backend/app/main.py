from fastapi import FastAPI

from app.api.chat import router as chat_router

app = FastAPI(title="haoshijia-agent")


@app.get("/")
def health_check() -> dict:
    return {"status": "ok"}


# 注册聊天接口，直接调用完整 Agent 工作流。
app.include_router(chat_router)

