import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_product_page import ProductListPage
from data.test_data import TestData


class TestAdminScenarios:
    """Административные сценарии"""
    
    @pytest.fixture
    def admin_login_fixture(self, driver, base_url):
        """Фикстура для логина в админку"""
        login_page = LoginPage(driver, base_url, login_url="/administration")
        login_page.open_login_page()
        login_page.fill_login_form("admin@admin.com", "admin123").click_login_button()
        return DashboardPage(driver, base_url)
    
    def test_admin_can_login_and_logout(self, driver, base_url):
        login_page = LoginPage(driver, base_url, login_url="/administration")
        login_page.open_login_page()
        
        login_page.fill_login_form("admin@admin.com", "admin123").click_login_button()
        
        dashboard = DashboardPage(driver, base_url)
        assert dashboard.is_dashboard_displayed(), "Дашборд не отображается после логина"
        
        dashboard.perform_logout()
        login_page._wait_for_page_load()
        assert login_page.is_login_form_displayed(), "Не вернулись на страницу логина"
    
    def test_add_new_product(self, driver, base_url, admin_login_fixture):
        dashboard = admin_login_fixture
        product_list_page = dashboard.navigate_to_products()
        
        product_form_page = product_list_page.click_add_new_product()
        product_name = TestData.generate_product_name()
        
        product_list_page = product_form_page.create_product(
            name=product_name,
            price="199.99",
            quantity="50"
        )
        
        assert product_list_page.is_success_message_displayed(), \
            "Сообщение об успешном создании не отобразилось"
        
        success_text = product_list_page.get_success_message_text()
        assert "successful" in success_text.lower() or "создан" in success_text.lower(), \
            f"Неожиданный текст сообщения: {success_text}"
    
    def test_delete_product(self, driver, base_url, admin_login_fixture):
        dashboard = admin_login_fixture
        product_list_page = dashboard.navigate_to_products()
        
        initial_count = product_list_page.get_product_count()
        assert initial_count > 0, "Нет товаров для удаления"
        
        product_list_page.click_delete_on_first_product().confirm_deletion()
        
        assert product_list_page.is_success_message_displayed(), \
            "Сообщение об успешном удалении не отобразилось"