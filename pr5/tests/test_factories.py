from tests.factories import ProductFactory, OrderFactory


def test_product_factory_build():
    product = ProductFactory.build()

    assert product.price > 0
    assert product.name != ""


def test_product_batch_generation():
    products = ProductFactory.build_batch(10)

    assert len(products) == 10

    for product in products:
        assert product.name != ""


def test_order_with_client_generation():
    order = OrderFactory.build()

    assert order.client is not None
    assert "@" in order.client.email
    assert order.total_price > 0
