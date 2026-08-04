# Імпортуємо клас Page для підказок типів.
from playwright.sync_api import Page

# Імпортуємо базову адресу сайту.
from config import BASE_URL


# Базовий клас для всіх сторінок.
class BasePage:

    # Конструктор класу.
    def __init__(self, page: Page):

        # Зберігаємо об'єкт сторінки Playwright.
        self.page = page

    # Метод відкриття сторінки.
    def open(self, path: str = ""):

        # Відкриваємо сторінку за повною адресою.
        self.page.goto(f"{BASE_URL}{path}")