from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.admin_product_page import ProductListPage  # Импорт в начале файла


class DashboardPage(BasePage):
    """Дашборд администратора"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "h1.dashboard-title")
    
    DASHBOARD_TITLE = (By.CSS_SELECTOR, "h1.dashboard-title")
    USER_ICON = (By.CSS_SELECTOR, "a#header_logout")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a.logout")
    CATALOG_MENU = (By.ID, "subtab-AdminCatalog")
    PRODUCTS_LINK = (By.ID, "subtab-AdminProducts")
    
    def is_dashboard_displayed(self) -> bool:
        """Проверить отображение дашборда (метод проверки)"""
        return self.is_element_visible(self.DASHBOARD_TITLE)
    
    def navigate_to_products(self):
        """Перейти в раздел товаров (метод действия)"""
        self.click(self.CATALOG_MENU)
        self.click(self.PRODUCTS_LINK)
        return ProductListPage(self.driver, self.base_url)
    
    def perform_logout(self):
        """Выполнить выход из админки (метод действия)"""
        self.click(self.USER_ICON)
        self.click(self.LOGOUT_BUTTON)