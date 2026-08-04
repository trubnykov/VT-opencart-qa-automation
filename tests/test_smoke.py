# Імпортуємо Page Object головної сторінки.
from pages.home_page import HomePage


# Перевіряємо, що головна сторінка відкривається.
def test_home_page_is_open(home_page: HomePage):

    # Перевіряємо заголовок сторінки.
    assert "OpenCart" in home_page.page.title()