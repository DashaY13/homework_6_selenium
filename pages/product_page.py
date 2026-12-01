from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    """Карточка товара"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "div#product-description")
    
    PRODUCT_NAME = (By.CSS_SELECTOR, "h1.h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "span.current-price")
    PRODUCT_DESCRIPTION = (By.CSS_SELECTOR, "div#product-description")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[data-button-action='add-to-cart']")
    QUANTITY_INPUT = (By.CSS_SELECTOR, "input#quantity_wanted")
    PRODUCT_IMAGES = (By.CSS_SELECTOR, "ul.product-images")
    CART_MODAL = (By.CSS_SELECTOR, "div#blockcart-modal")
    GO_TO_CART_BUTTON = (By.CSS_SELECTOR, "a.btn-primary[href*='cart']")
    
    def open_product(self, product_id: int):
        """Открыть страницу товара"""
        self.open(f"/art/{product_id}-some-product.html")
    
    def get_product_name(self) -> str:
        """Получить название товара"""
        return self.get_text(self.PRODUCT_NAME)
    
    def get_product_price(self) -> str:
        """Получить цену товара"""
        return self.get_text(self.PRODUCT_PRICE)
    
    def add_to_cart(self):
        """Добавить товар в корзину"""
        self.click(self.ADD_TO_CART_BUTTON)
        
        # Ждем появления модального окна корзины
        self.wait.until(
            EC.visibility_of_element_located(self.CART_MODAL)
        )
    
    def go_to_cart(self):
        """Перейти в корзину после добавления товара"""
        self.click(self.GO_TO_CART_BUTTON)