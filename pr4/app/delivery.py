import time


class DeliveryAPI:
    # API для розрахунку вартості доставки

    def calculate_shipping(self, city: str) -> float:
        time.sleep(2)  # Імітація затримки мережевого запиту

        prices = {
            "Київ": 50.0,
            "Львів": 80.0,
            "Одеса": 75.0,
            "Харків": 65.0,
        }

        if city not in prices:
            raise ValueError(f"Місто '{city}' не підтримується")

        return prices[city]


class OrderManager:
    #Менеджер замовлень, що використовує DeliveryAPI

    def __init__(self, api: DeliveryAPI):
        self.api = api

    def get_total_price(self, cart_value: float, city: str) -> float:
        shipping = self.api.calculate_shipping(city)
        return cart_value + shipping
