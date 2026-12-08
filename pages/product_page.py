import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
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
    
    @allure.step("Открыть товар по ID: {product_id}")
    def open_product_by_id(self, product_id: int):
        self._log(f"Открытие товара с ID: {product_id}")
        self.open(f"/index.php?id_product={product_id}&controller=product")
        self._log(f"Товар с ID {product_id} открыт")
    
    @allure.step("Получить название товара")
    def get_product_name(self) -> str:
        name = self.get_text(self.PRODUCT_NAME)
        self._log(f"Название товара: {name}")
        return name
    
    @allure.step("Получить цену товара")
    def get_product_price(self) -> str:
        price = self.get_text(self.PRODUCT_PRICE)
        self._log(f"Цена товара: {price}")
        return price
    
    @allure.step("Проверить отображение описания товара")
    def is_product_description_displayed(self) -> bool:
        return self.is_element_visible(self.PRODUCT_DESCRIPTION)
    
    @allure.step("Проверить отображение кнопки 'В корзину'")
    def is_add_to_cart_button_displayed(self) -> bool:
        return self.is_element_visible(self.ADD_TO_CART_BUTTON)
    
    @allure.step("Нажать кнопку 'В корзину'")
    def click_add_to_cart(self):
        self._log("Нажатие кнопки 'В корзину'")
        self.click(self.ADD_TO_CART_BUTTON)
        self._log("Товар добавлен в корзину")
    
    @allure.step("Дождаться модального окна корзины")
    def wait_for_cart_modal(self):
        self._log("Ожидание модального окна корзины")
        self._wait_for_element_visible(self.CART_MODAL)
        self._log("Модальное окно корзины появилось")
    
    @allure.step("Перейти в корзину")
    def click_go_to_cart(self):
        self._log("Переход в корзину")
        self.click(self.GO_TO_CART_BUTTON)
        self._log("Перешли в корзину")