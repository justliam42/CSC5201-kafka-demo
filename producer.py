from fastapi import FastAPI
from aiokafka import AIOKafkaProducer
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.producer = AIOKafkaProducer(
        bootstrap_servers="kafka:9092"
    )

    await app.state.producer.start()
    yield
    await app.state.producer.stop()


app = FastAPI(lifespan=lifespan)


@app.post("/send")
async def send(message: str):
    await app.state.producer.send_and_wait(
        "messages",
        message.encode("utf-8")
    )

    return {"sent": message}
