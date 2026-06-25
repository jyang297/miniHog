from dataclasses import dataclass

from fastapi import APIRouter, FastAPI

from products.analytics.routes import router as analytics_router
from products.feature_flags.routes import router as feature_flags_router


@dataclass(frozen=True)
class Product:
    key: str
    name: str
    description: str
    nav_label: str
    nav_path: str
    status: str


PRODUCTS: tuple[Product, ...] = (
    Product(
        key="analytics",
        name="Analytics",
        description="Event trends and product usage analysis.",
        nav_label="Analytics",
        nav_path="/analytics",
        status="active",
    ),
    Product(
        key="feature_flags",
        name="Feature Flags",
        description="Configure and evaluate feature flags.",
        nav_label="Feature Flags",
        nav_path="/feature_flags",
        status="placeholder",
    ),
)


product_router = APIRouter(prefix="/api/products", tags=["products"])


@product_router.get("")
def list_products() -> list[dict[str, str]]:
    return [
        {
            "key": product.key,
            "name": product.name,
            "description": product.description,
            "nav_label": product.nav_label,
            "nav_path": product.nav_path,
            "status": product.status,
        }
        for product in PRODUCTS
    ]


def register_product_routes(app: FastAPI) -> None:
    app.include_router(product_router)
    app.include_router(analytics_router)
    app.include_router(feature_flags_router)
