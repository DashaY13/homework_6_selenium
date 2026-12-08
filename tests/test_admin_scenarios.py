import allure
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_product_page import ProductListPage
from data.test_data import TestData


@allure.epic("PrestaShop Admin")
@allure.feature("Административные сценарии")
class TestAdminScenarios:
    """Административные сценарии"""
    
    @pytest.fixture
    def admin_login_fixture(self, driver, base_url):
        login_page = LoginPage(driver, base_url, login_url="/administration")
        login_page.open_login_page()
        login_page.fill_login_form("admin@admin.com", "admin123").click_login_button()
        return DashboardPage(driver, base_url)
    
    @allure.story("Логин и разлогин")
    @allure.title("Тест логина и разлогина в админку")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_admin_can_login_and_logout(self, driver, base_url):
        login_page = LoginPage(driver, base_url, login_url="/administration")
        login_page.open_login_page()
        
        with allure.step("Заполнение формы логина корректными данными"):
            login_page.fill_login_form("admin@admin.com", "admin123").click_login_button()
        
        with allure.step("Проверка отображения дашборда"):
            dashboard = DashboardPage(driver, base_url)
            assert dashboard.is_dashboard_displayed(), "Дашборд не отображается после логина"
        
        with allure.step("Выполнение разлогина"):
            dashboard.perform_logout()
        
        with allure.step("Проверка возврата на страницу логина"):
            login_page._wait_for_page_load()
            assert login_page.is_login_form_displayed(), "Не вернулись на страницу логина"
    
    @allure.story("Управление товарами")
    @allure.title("Тест добавления нового товара")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_new_product(self, driver, base_url, admin_login_fixture):
        dashboard = admin_login_fixture
        
        with allure.step("Переход в раздел управления товарами"):
            product_list_page = dashboard.navigate_to_products()
        
        with allure.step("Нажатие кнопки 'Добавить новый товар'"):
            product_form_page = product_list_page.click_add_new_product()
        
        product_name = TestData.generate_product_name()
        
        with allure.step(f"Создание товара с именем: {product_name}"):
            product_list_page = product_form_page.create_product(
                name=product_name,
                price="199.99",
                quantity="50"
            )
        
        with allure.step("Проверка сообщения об успешном создании"):
            assert product_list_page.is_success_message_displayed(), \
                "Сообщение об успешном создании не отобразилось"
            
            success_text = product_list_page.get_success_message_text()
            assert "successful" in success_text.lower() or "создан" in success_text.lower(), \
                f"Неожиданный текст сообщения: {success_text}"
    
    @allure.story("Управление товарами")
    @allure.title("Тест удаления товара")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_product(self, driver, base_url, admin_login_fixture):
        dashboard = admin_login_fixture
        
        with allure.step("Переход в раздел управления товарами"):
            product_list_page = dashboard.navigate_to_products()
        
        with allure.step("Проверка наличия товаров для удаления"):
            initial_count = product_list_page.get_product_count()
            assert initial_count > 0, "Нет товаров для удаления"
        
        with allure.step("Удаление первого товара в списке"):
            product_list_page.click_delete_on_first_product().confirm_deletion()
        
        with allure.step("Проверка сообщения об успешном удалении"):
            assert product_list_page.is_success_message_displayed(), \
                "Сообщение об успешном удалении не отобразилось"