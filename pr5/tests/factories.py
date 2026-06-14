import factory
from faker import Faker
from app.models import Product, Client, Order

fake = Faker()


class ProductFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Product

    id = factory.Sequence(lambda n: n + 1)
    name = factory.LazyAttribute(lambda _: fake.word())
    price = factory.LazyAttribute(lambda _: fake.pyfloat(min_value=10, max_value=1000))
    description = factory.LazyAttribute(lambda _: fake.sentence())


class ClientFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Client

    id = factory.Sequence(lambda n: n + 1)
    name = factory.LazyAttribute(lambda _: fake.name())
    email = factory.LazyAttribute(lambda _: fake.unique.email())
    phone = factory.LazyAttribute(lambda _: fake.phone_number())


class OrderFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Order

    id = factory.Sequence(lambda n: n + 1)
    total_price = factory.LazyAttribute(lambda _: fake.pyfloat(min_value=50, max_value=5000))
    client = factory.SubFactory(ClientFactory)
