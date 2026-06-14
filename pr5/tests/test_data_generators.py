from faker import Faker

fake = Faker()


def test_faker_basics():
    address = fake.address()
    phone_number = fake.phone_number()
    company = fake.company()

    assert isinstance(phone_number, str)
    assert len(phone_number) > 5
