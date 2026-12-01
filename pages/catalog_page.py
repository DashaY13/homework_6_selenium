from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CatalogPage(BasePage):
    """Страница каталога"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "div#js-product-list")
    
    CATEGORY_TITLE = (By.CSS_SELECTOR, "h1.h1")
    PRODUCT_LIST = (By.CSS_SELECTOR, "div#js-product-list")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "span.price")
    PAGINATION = (By.CSS_SELECTOR, "nav.pagination")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "div#products-sort-order")
    BREADCRUMB = (By.CSS_SELECTOR, "nav.breadcrumb")
    
    def open_art_catalog(self):
        """Открыть каталог Art"""
        self.open("/3-art")
    
    def get_all_prices(self) -> list:
        """Получить цены всех товаров в каталоге"""
        price_elements = self.find_elements(self.PRODUCT_PRICES)
        return [price.text for price in price_elements if price.text]