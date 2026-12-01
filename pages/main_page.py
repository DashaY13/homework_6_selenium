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
    
    def open_main_page(self):
        """Открыть главную страницу"""
        self.open("/")
    
    def is_logo_displayed(self) -> bool:
        """Проверить отображение логотипа"""
        return self.is_element_visible(self.LOGO)
    
    def is_search_input_displayed(self) -> bool:
        """Проверить отображение поля поиска"""
        return self.is_element_visible(self.SEARCH_INPUT)
    
    def is_cart_icon_displayed(self) -> bool:
        """Проверить отображение иконки корзины"""
        return self.is_element_visible(self.CART_ICON)
    
    def is_popular_products_displayed(self) -> bool:
        """Проверить отображение блока популярных товаров"""
        return self.is_element_visible(self.POPULAR_PRODUCTS)
    
    def get_all_prices(self) -> list:
        """Получить список цен"""
        return [price.text for price in self.find_elements(self.PRODUCT_PRICES) if price.text]
    
    def click_random_product(self) -> str:
        """Кликнуть по случайному товару и вернуть его название"""
        import random
        products = self.find_elements(self.PRODUCTS)
        if not products:
            raise Exception("Нет товаров на главной странице")
        
        random_product = random.choice(products)
        product_name = random_product.find_element(*self.PRODUCT_NAMES).text
        random_product.click()
        return product_name