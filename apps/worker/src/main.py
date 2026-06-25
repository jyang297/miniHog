import asyncio
import json
import signal

from aiokafka import AIOKafkaConsumer

from config import settings
from events import CapturedEvent
from storage import EventStorage


async def consume_events() -> None:
    storage = EventStorage()
    storage.ensure_schema()

    consumer = AIOKafkaConsumer(
        settings.kafka_events_topic,
        bootstrap_servers=settings.kafka_bootstrap_servers,
        group_id=settings.kafka_consumer_group,
        enable_auto_commit=True,
        value_deserializer=lambda value: json.loads(value.decode("utf-8")),
    )
    await consumer.start()
    try:
        async for message in consumer:
            event = CapturedEvent.model_validate(message.value)
            storage.insert(event)
            print(f"ingested event_id={event.event_id} event={event.event}", flush=True)
    finally:
        await consumer.stop()


async def main() -> None:
    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()

    for signame in ("SIGINT", "SIGTERM"):
        loop.add_signal_handler(getattr(signal, signame), stop_event.set)

    task = asyncio.create_task(consume_events())
    await stop_event.wait()
    task.cancel()
    await asyncio.gather(task, return_exceptions=True)


if __name__ == "__main__":
    asyncio.run(main())
