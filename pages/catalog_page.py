import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from services.logger import logger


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
        logger.info("Открытие каталога Art")
        self.open("/3-art")
    
    def is_category_title_displayed(self) -> bool:
        return self.is_element_visible(self.CATEGORY_TITLE)
    
    def is_product_list_displayed(self) -> bool:
        return self.is_element_visible(self.PRODUCT_LIST)
    
    def is_pagination_displayed(self) -> bool:
        return self.is_element_visible(self.PAGINATION)
    
    def is_sort_dropdown_displayed(self) -> bool:
        return self.is_element_visible(self.SORT_DROPDOWN)
    
    def is_breadcrumb_displayed(self) -> bool:
        return self.is_element_visible(self.BREADCRUMB)
    
    def get_all_prices(self) -> list:
        prices = [price.text for price in self.find_elements(self.PRODUCT_PRICES) if price.text]
        logger.debug(f"Получено цен в каталоге: {len(prices)}")
        return prices