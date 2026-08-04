# Імпортуємо бібліотеку pytest.
import pytest

# Імпортуємо тип Page для підказок типів.
from playwright.sync_api import Page

# Імпортуємо Page Object головної сторінки.
from pages.home_page import HomePage


# Створюємо фікстуру головної сторінки.
@pytest.fixture
def home_page(page: Page) -> HomePage:

    # Створюємо об'єкт HomePage.
    home = HomePage(page)

    # Відкриваємо головну сторінку.
    home.open()

    # Повертаємо готовий Page Object.
    return home