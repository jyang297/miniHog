from product_registry import PRODUCTS


def test_registry_contains_initial_products() -> None:
    keys = {product.key for product in PRODUCTS}

    assert keys == {"analytics", "feature_flags"}


def test_product_registry_has_navigation_paths() -> None:
    for product in PRODUCTS:
        assert product.nav_label
        assert product.nav_path.startswith("/")
