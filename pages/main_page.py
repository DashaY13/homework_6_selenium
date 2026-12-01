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
    
    def get_all_prices(self) -> list:
        """Получить список цен всех товаров"""
        price_elements = self.find_elements(self.PRODUCT_PRICES)
        return [price.text for price in price_elements if price.text]
    
    def get_product_names(self) -> list:
        """Получить названия всех товаров"""
        name_elements = self.find_elements(self.PRODUCT_NAMES)
        return [name.text for name in name_elements if name.text]
    
    def click_random_product(self):
        """Кликнуть по случайному товару и вернуть его название"""
        import random
        products = self.find_elements(self.PRODUCTS)
        if not products:
            raise Exception("Нет товаров на главной странице")
        
        random_product = random.choice(products)
        product_name = random_product.find_element(*self.PRODUCT_NAMES).text
        random_product.click()
        return product_name