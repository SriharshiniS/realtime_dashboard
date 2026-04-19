from fastapi import FastAPI, WebSocket
import random
import asyncio

from backend.ml_model import ModelService
from backend.alerts import send_alert
from backend.db import insert_log

app = FastAPI()
model = ModelService()

@app.get("/")
def home():
    return {"message": "Real-Time AI Dashboard Running"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    while True:
        value = random.randint(1, 10)
        prediction = model.predict(value)

        send_alert(value, prediction)
        insert_log(value, prediction)

        await websocket.send_json({
            "value": value,
            "prediction": int(prediction)
        })

        await asyncio.sleep(2)