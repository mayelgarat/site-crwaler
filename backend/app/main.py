from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from typing import Dict
import os
import re

from .models import LoginRequest, LoginResponse, ErrorResponse
from .connectors import get_connector
from .exceptions import InvalidCredentials, InvalidWebsite

app = FastAPI(title="Site Crawler API", version="0.1.2")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SAFE_RX = re.compile(r"[^a-zA-Z0-9._-]")

def safe_name(s: str) -> str:
    return SAFE_RX.sub("", s)

def files_base(website: str) -> str:
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "files", website))

def deal_path(website: str, deal_id: str) -> str:
    base = files_base(safe_name(website))
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, f"{safe_name(deal_id)}.txt")

@app.post("/api/login", response_model=LoginResponse, responses={
    400: {"model": ErrorResponse},
    401: {"model": ErrorResponse},
})
async def login(payload: LoginRequest):
    try:
        connector = get_connector(payload.website)
        result = connector.login(payload.username, payload.password)

        for d in result.deals:
            has_file = getattr(d, "has_file", False)
            if has_file:
                path = deal_path(payload.website, d.id)
                if not os.path.exists(path):
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(f"Demo file for deal {d.id} on {payload.website}\n")

        return LoginResponse(token=result.token, deals=result.deals)
    except InvalidWebsite:
        raise HTTPException(status_code=400, detail="Unknown website key. Use 'fo1' or 'fo2'.")
    except InvalidCredentials:
        raise HTTPException(status_code=401, detail="Invalid username or password.")

@app.get("/api/deals/{website}/{deal_id}/exists")
async def deal_file_exists(website: str, deal_id: str) -> Dict[str, bool]:
    path = deal_path(website, deal_id)
    return {"exists": os.path.exists(path)}

@app.get("/api/deals/{website}/{deal_id}/download")
async def download_deal_file(website: str, deal_id: str):
    path = deal_path(website, deal_id)
    if os.path.exists(path):
        return FileResponse(path, filename=f"{deal_id}.txt")
    raise HTTPException(status_code=404, detail="No file for this deal or file not found.")

@app.get("/")
async def root() -> Dict[str, str]:
    return {"status": "ok", "service": "site-crawler-api"}