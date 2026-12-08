import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MainPage(BasePage):
    """Главная страница магазина"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "div#content-wrapper")
    
    LOGO = (By.CSS_SELECTOR, "img[alt='PrestaShop']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[name='s']")
    CART_ICON = (By.CSS_SELECTOR, "div#_desktop_cart a")
    POPULAR_PRODUCTS = (By.CSS_SELECTOR, "section#popular-products")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "span.price")
    PRODUCT_NAMES = (By.CSS_SELECTOR, "h3.h3.product-title a")
    PRODUCTS = (By.CSS_SELECTOR, "div.product-miniature")
    
    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self._log("Открытие главной страницы")
        self.open("/")
        self._log("Главная страница открыта")
    
    @allure.step("Проверить отображение логотипа")
    def is_logo_displayed(self) -> bool:
        return self.is_element_visible(self.LOGO)
    
    @allure.step("Проверить отображение поля поиска")
    def is_search_input_displayed(self) -> bool:
        return self.is_element_visible(self.SEARCH_INPUT)
    
    @allure.step("Проверить отображение иконки корзины")
    def is_cart_icon_displayed(self) -> bool:
        return self.is_element_visible(self.CART_ICON)
    
    @allure.step("Проверить отображение блока популярных товаров")
    def is_popular_products_displayed(self) -> bool:
        return self.is_element_visible(self.POPULAR_PRODUCTS)
    
    @allure.step("Получить все цены на главной странице")
    def get_all_prices(self) -> list:
        self._log("Получение всех цен")
        prices = [price.text for price in self.find_elements(self.PRODUCT_PRICES) if price.text]
        self._log(f"Получено цен: {len(prices)}")
        return prices
    
    @allure.step("Кликнуть по случайному товару и вернуть его название")
    def click_random_product(self) -> str:
        import random
        products = self.find_elements(self.PRODUCTS)
        if not products:
            raise Exception("Нет товаров на главной странице")
        
        random_product = random.choice(products)
        product_name = random_product.find_element(*self.PRODUCT_NAMES).text
        self._log(f"Выбран случайный товар: {product_name}")
        random_product.click()
        return product_name