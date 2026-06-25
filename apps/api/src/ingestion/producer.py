from aiokafka import AIOKafkaProducer

from common.config import settings
from ingestion.schemas import CapturedEvent


class EventProducer:
    def __init__(self) -> None:
        self._producer: AIOKafkaProducer | None = None

    async def start(self) -> None:
        self._producer = AIOKafkaProducer(
            bootstrap_servers=settings.kafka_bootstrap_servers,
            value_serializer=lambda value: value.model_dump_json().encode("utf-8"),
        )
        await self._producer.start()

    async def stop(self) -> None:
        if self._producer is not None:
            await self._producer.stop()
            self._producer = None

    async def publish(self, event: CapturedEvent) -> None:
        if self._producer is None:
            raise RuntimeError("Event producer has not been started")

        await self._producer.send_and_wait(settings.kafka_events_topic, event)
