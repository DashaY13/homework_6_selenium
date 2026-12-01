import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_product_page import ProductListPage
from data.test_data import TestData


class TestAdminScenarios:
    """Административные сценарии"""
    
    @pytest.fixture
    def admin_login(self, driver, base_url):
        """Фикстура: логин в админку"""
        login_page = LoginPage(driver, base_url, login_url="/administration")
        login_page.open_login_page()
        login_success = login_page.login("admin@admin.com", "admin123")
        assert login_success, f"Не удалось залогиниться: {login_page.get_error_message()}"
        return DashboardPage(driver, base_url)
    
    def test_admin_can_login_and_logout(self, driver, base_url):
        login_page = LoginPage(driver, base_url, login_url="/administration")
        login_page.open_login_page()
        
        login_success = login_page.login("admin@admin.com", "admin123")
        assert login_success, f"Логин не удался: {login_page.get_error_message()}"
        
        dashboard = DashboardPage(driver, base_url)
        assert dashboard.is_dashboard_displayed(), "Дашборд не отображается"
        
        dashboard.logout()
        login_page.wait_for_page_load()
        assert login_page.is_element_visible(login_page.LOGIN_FORM), "Не вернулись на страницу логина"
    
    def test_add_new_product(self, driver, base_url, admin_login):
        dashboard = admin_login
        product_list_page = dashboard.navigate_to_products()
        
        product_form_page = product_list_page.click_add_new_product()
        product_name = TestData.generate_product_name()
        
        product_list_page = product_form_page.create_product(
            name=product_name,
            price="199.99",
            quantity="50"
        )
        
        assert product_list_page.is_success_message_displayed(), \
            f"Сообщение об успехе не отобразилось"
        
        success_text = product_list_page.get_success_message_text()
        assert "successful" in success_text.lower() or "создан" in success_text.lower()
    
    def test_delete_product(self, driver, base_url, admin_login):
        dashboard = admin_login
        product_list_page = dashboard.navigate_to_products()
        
        initial_count = product_list_page.get_product_count()
        assert initial_count > 0, "Нет товаров для удаления"
        
        deleted = product_list_page.delete_first_product()
        assert deleted, "Не удалось удалить товар"
        assert product_list_page.is_success_message_displayed(), "Нет сообщения об успешном удалении"