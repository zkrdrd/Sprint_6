import allure
import pytest

from helpers.data import BaseURL, OrderData
from pages.home_page import HomePage
from pages.order_page import OrderPage


class TestOrderScooter:
    @allure.title("Позитивный сценарий заказа самоката:")
    @pytest.mark.parametrize("entry_point, user_data", OrderData.TEST_DATA)
    def test_order_scooter_full_flow(self, driver, entry_point, user_data):
        """
        Позитивный сценарий заказа самоката:
        1. Открыть главную страницу.
        2. Нажать кнопку «Заказать» (вверху или внизу).
        3. Заполнить обе формы заказа.
        4. Подтвердить заказ.
        5. Убедиться, что появилось сообщение «Заказ оформлен».
        """
        home_page = HomePage(driver)
        home_page.open(BaseURL.URL)
        home_page.close_cookie_banner()
        home_page.click_order_button(entry_point)
        order_page = OrderPage(driver)
        order_page.fill_first_form(
            name=user_data["name"],
            surname=user_data["surname"],
            address=user_data["address"],
            metro=user_data["metro"],
            phone=user_data["phone"],
        )
        order_page.fill_second_form(
            date=user_data["date"],
            rental_period=user_data["rental_period"],
            color=user_data["color"],
            comment=user_data["comment"],
        )

        order_page.confirm_order()

        success_text = order_page.get_success_message()
        assert (
            "Заказ оформлен" in success_text
        ), f"Ожидалось сообщение 'Заказ оформлен', получено: {success_text}"
