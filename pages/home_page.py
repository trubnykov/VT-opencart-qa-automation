# Імпортуємо базовий клас сторінки.
from pages.base_page import BasePage


# Page Object головної сторінки.
class HomePage(BasePage):

    # Відносний шлях головної сторінки.
    PATH = ""

    # Метод відкриття головної сторінки.
    def open(self):

        # Викликаємо метод базового класу.
        super().open(self.PATH)