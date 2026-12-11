import asyncio

from fastapi import FastAPI
from aiokafka import AIOKafkaConsumer
from contextlib import asynccontextmanager, suppress


messages = []


async def consume(consumer):
    async for record in consumer:
        message = record.value.decode("utf-8")

        messages.append(message)

        print(
            f"Received: {message}, "
            f"partition={record.partition}, "
            f"offset={record.offset}",
            flush=True
        )


@asynccontextmanager
async def lifespan(app: FastAPI):
    consumer = AIOKafkaConsumer(
        "messages",
        bootstrap_servers="kafka:9092",
        group_id="demo-consumer",
        auto_offset_reset="earliest"
    )
    await consumer.start()
    task = asyncio.create_task(consume(consumer))
    yield
    task.cancel()
    with suppress(asyncio.CancelledError):
        await task
    await consumer.stop()

app = FastAPI(lifespan=lifespan)

@app.get("/messages")
async def get_messages():
    return messages
