from fastapi import FastAPI, HTTPException
from bank import TransferRequest

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}

@app.post("/login")
def login():
    return {"message": "Successful Login"}

@app.post("/register")
def login():
    return {"message": "Successful Register"}

@app.post("/transfer")
def transfer(data: TransferRequest):
    return {"message": "transfer"}
    sender_balance = get_balance(data.sender_account)
    if data.amount > sender_balance:
        raise HTTPException(status_code=400, detail="Saldo tidak cukup")
    
    if not account_exists(data.receiver_account):
        raise HTTTPException(status_code=400, detail="Rekening tujuan tidak ditemukan")

    if not verify_pin(data.sender_account, data.pin):
        raise HTTPException(status_code=401, detail="PIN salah")

    # 4. Proses transfer
    deduct_balance(data.sender_account, data.amount)
    add_balance(data.receiver_account, data.amount)

    # 5. Return response sukses
    return {"message": "Transfer berhasil", "amount": data.amount, "to": data.receiver_account}

'''
@app.patch()

@app.put()

@app.delete()
'''


