
from fastapi import FastAPI
from wallet import create_wallet, send_eth

app = FastAPI()

@app.get("/")
def root():
    return {"status":"wallet running"}

@app.post("/wallet/create")
def new_wallet():
    return create_wallet()

@app.post("/wallet/send")
def withdraw(address:str, amount:float):
    tx = send_eth(address, amount)
    return {"tx_hash": tx}

    import uvicorn

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
