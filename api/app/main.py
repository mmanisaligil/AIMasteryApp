from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import auth, wallet, tiles, receipts, disputes, health, runs

app = FastAPI(title="AI Mastery App API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(wallet.router)
app.include_router(tiles.router)
app.include_router(receipts.router)
app.include_router(disputes.router)
app.include_router(health.router)
app.include_router(runs.router)
