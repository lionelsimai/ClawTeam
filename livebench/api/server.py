"""
ClawTeam API Server
"""
from typing import Dict, List
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(title="ClawTeam")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
states: Dict[str, dict] = {}; conns: List[WebSocket] = []
@app.websocket("/ws")
async def ws(w: WebSocket):
    await w.accept(); conns.append(w)
    try:
        await w.send_json({"type":"init","agents":states})
        while True: await w.receive_text()
    except WebSocketDisconnect:
        if w in conns: conns.remove(w)
@app.get("/api/state")
def get_state(): return {"agents": states}
if __name__=="__main__":
    import uvicorn; uvicorn.run(app, host="0.0.0.0", port=8000)
