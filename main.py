from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from plaid_service import create_link_token, exchange_public_token, get_holdings

app = FastAPI()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # frontend port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/create_link_token")
def link_token():
    return create_link_token()

@app.post("/api/set_access_token")
def set_access_token(public_token: str):
    return exchange_public_token(public_token)

@app.get("/api/holdings")
def holdings():
    return get_holdings()
