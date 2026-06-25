from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from common.config import settings
from ingestion.producer import EventProducer
from ingestion.routes import router as ingestion_router
from products.analytics.service import AnalyticsService
from product_registry import register_product_routes


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.event_producer = EventProducer()
    app.state.analytics_service = AnalyticsService()
    await app.state.event_producer.start()
    yield
    await app.state.event_producer.stop()


app = FastAPI(title="miniPostHog API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingestion_router)
register_product_routes(app)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
