import allure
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
    
    @allure.step("Открыть каталог Art")
    def open_art_catalog(self):
        self._log("Открытие каталога Art")
        self.open("/3-art")
        self._log("Каталог Art открыт")
    
    @allure.step("Проверить отображение заголовка категории")
    def is_category_title_displayed(self) -> bool:
        return self.is_element_visible(self.CATEGORY_TITLE)
    
    @allure.step("Проверить отображение списка товаров")
    def is_product_list_displayed(self) -> bool:
        return self.is_element_visible(self.PRODUCT_LIST)
    
    @allure.step("Проверить отображение пагинации")
    def is_pagination_displayed(self) -> bool:
        return self.is_element_visible(self.PAGINATION)
    
    @allure.step("Проверить отображение сортировки")
    def is_sort_dropdown_displayed(self) -> bool:
        return self.is_element_visible(self.SORT_DROPDOWN)
    
    @allure.step("Проверить отображение хлебных крошек")
    def is_breadcrumb_displayed(self) -> bool:
        return self.is_element_visible(self.BREADCRUMB)
    
    @allure.step("Получить цены всех товаров в каталоге")
    def get_all_prices(self) -> list:
        self._log("Получение цен в каталоге")
        prices = [price.text for price in self.find_elements(self.PRODUCT_PRICES) if price.text]
        self._log(f"Получено цен: {len(prices)}")
        return prices