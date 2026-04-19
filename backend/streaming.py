import asyncio
import random
from backend.ml_model import ModelService
from backend.alerts import send_alert
from backend.db import insert_log

class StreamGenerator:
    def __init__(self):
        self.model = ModelService()

    async def generate_stream(self, websocket):
        """
        Continuously generates data and sends via WebSocket
        """

        while True:
            # Simulated streaming input
            value = random.randint(1, 10)
            feature1 = random.random()
            feature2 = random.random()

            # ML prediction
            prediction = self.model.predict(value)

            # Alerts
            send_alert(value, prediction)

            # Store in DB
            insert_log(value, prediction)

            # Payload
            data = {
                "value": value,
                "feature1": feature1,
                "feature2": feature2,
                "prediction": int(prediction)
            }

            # Send to frontend
            await websocket.send_json(data)

            # simulate real-time delay
            await asyncio.sleep(2)