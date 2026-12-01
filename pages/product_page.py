from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC  # Импорт в начале
from pages.base_page import BasePage


class ProductPage(BasePage):
    """Карточка товара"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "div#product-description")
    
    PRODUCT_NAME = (By.CSS_SELECTOR, "h1.h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "span.current-price")
    PRODUCT_DESCRIPTION = (By.CSS_SELECTOR, "div#product-description")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[data-button-action='add-to-cart']")
    PRODUCT_IMAGES = (By.CSS_SELECTOR, "ul.product-images")
    CART_MODAL = (By.CSS_SELECTOR, "div#blockcart-modal")
    GO_TO_CART_BUTTON = (By.CSS_SELECTOR, "a.btn-primary[href*='cart']")
    
    def open_product_by_id(self, product_id: int):
        """Открыть товар по ID"""
        self.open(f"/index.php?id_product={product_id}&controller=product")
    
    def get_product_name(self) -> str:
        """Получить название товара (метод проверки)"""
        return self.get_text(self.PRODUCT_NAME)
    
    def get_product_price(self) -> str:
        """Получить цену товара (метод проверки)"""
        return self.get_text(self.PRODUCT_PRICE)
    
    def is_product_description_displayed(self) -> bool:
        """Проверить отображение описания (метод проверки)"""
        return self.is_element_visible(self.PRODUCT_DESCRIPTION)
    
    def is_add_to_cart_button_displayed(self) -> bool:
        """Проверить наличие кнопки 'В корзину' (метод проверки)"""
        return self.is_element_visible(self.ADD_TO_CART_BUTTON)
    
    def click_add_to_cart(self):
        """Нажать кнопку 'В корзину' (метод действия)"""
        self.click(self.ADD_TO_CART_BUTTON)
    
    def wait_for_cart_modal(self):
        """Дождаться модального окна корзины (метод действия)"""
        self._wait_for_element_visible(self.CART_MODAL)
    
    def click_go_to_cart(self):
        """Перейти в корзину (метод действия)"""
        self.click(self.GO_TO_CART_BUTTON)