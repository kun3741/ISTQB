import pytest
from app.delivery import OrderManager, DeliveryAPI


def test_calculate_total_success(mocker):
    shipping_cost = 50.0
    cart_value = 200.0
    city = "Київ"

    mock_api = mocker.Mock(spec=DeliveryAPI)
    mock_api.calculate_shipping.return_value = shipping_cost

    manager = OrderManager(api=mock_api)
    result = manager.get_total_price(cart_value, city)

    assert result == 250.0
    mock_api.calculate_shipping.assert_called_once_with(city)


def test_calculate_total_unsupported_city(mocker):
    mock_api = mocker.Mock(spec=DeliveryAPI)
    mock_api.calculate_shipping.side_effect = ValueError("Місто 'Запоріжжя' не підтримується")

    manager = OrderManager(api=mock_api)

    with pytest.raises(ValueError, match="не підтримується"):
        manager.get_total_price(200.0, "Запоріжжя")
