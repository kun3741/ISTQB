from playwright.sync_api import Page


def test_saucedemo_login_page_loads(page: Page):
    page.goto("https://www.saucedemo.com/")
    assert page.title() == "Swag Labs"


def test_successful_user_login(page: Page):
    page.goto("https://www.saucedemo.com/")

    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()

    assert page.url == "https://www.saucedemo.com/inventory.html"


def test_add_product_to_cart(page: Page):
    # Авторизація
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()

    # Додавання товару в кошик
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()

    # Перевірка лічильника кошика
    badge_text = page.locator("[data-test='shopping-cart-badge']").inner_text()
    assert badge_text == "1"
