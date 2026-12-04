import os
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="UZUM ANALYTICS API")

# Configure these values in the hosting provider's Environment Variables.
UZUM_API_BASE = os.getenv("UZUM_API_BASE", "https://api-seller.uzum.uz")
UZUM_SHOPS_PATH = os.getenv("UZUM_SHOPS_PATH", "/v1/shops")
UZUM_TOKEN = os.getenv("UZUM_API_TOKEN", "")
UZUM_AUTH_HEADER = os.getenv("UZUM_AUTH_HEADER", "Authorization")
UZUM_AUTH_PREFIX = os.getenv("UZUM_AUTH_PREFIX", "Bearer ")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to your deployed frontend domain before production.
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "uzum-analytics-backend"}

@app.get("/api/shops")
async def shops():
    if not UZUM_TOKEN:
        raise HTTPException(status_code=503, detail="UZUM_API_TOKEN server environment variable is not configured")

    headers = {UZUM_AUTH_HEADER: f"{UZUM_AUTH_PREFIX}{UZUM_TOKEN}"}
    url = UZUM_API_BASE.rstrip("/") + "/" + UZUM_SHOPS_PATH.lstrip("/")

    try:
        async with httpx.AsyncClient(timeout=25.0) as client:
            response = await client.get(url, headers=headers)
        if response.status_code >= 400:
            raise HTTPException(
                status_code=502,
                detail=f"Uzum API returned HTTP {response.status_code}. Check auth header settings and API access."
            )
        return response.json()
    except httpx.RequestError:
        raise HTTPException(status_code=502, detail="Could not connect to Uzum Seller API")
