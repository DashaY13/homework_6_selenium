from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import random
import string


class ProductListPage(BasePage):
    """Страница списка товаров в админке"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "table#table-product")
    
    ADD_NEW_PRODUCT_BUTTON = (By.CSS_SELECTOR, "a#page-header-desc-configuration-add")
    PRODUCT_TABLE = (By.CSS_SELECTOR, "table#table-product")
    PRODUCT_ROWS = (By.CSS_SELECTOR, "table#table-product tbody tr")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "div.alert-success")
    DELETE_BUTTON = (By.CSS_SELECTOR, "a.delete")
    CONFIRM_DELETE_BUTTON = (By.CSS_SELECTOR, "button.confirm")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input#product_name")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button#submit_search")
    
    def click_add_new_product(self):
        """Нажать кнопку добавления нового товара"""
        self.click(self.ADD_NEW_PRODUCT_BUTTON)
        return ProductFormPage(self.driver, self.base_url)
    
    def get_product_count(self) -> int:
        """Получить количество товаров в таблице"""
        return len(self.find_elements(self.PRODUCT_ROWS))
    
    def is_success_message_displayed(self) -> bool:
        """Проверить сообщение об успехе"""
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    
    def get_success_message_text(self) -> str:
        """Получить текст сообщения об успехе"""
        return self.get_text(self.SUCCESS_MESSAGE)
    
    def delete_first_product(self) -> bool:
        """Удалить первый товар из списка"""
        try:
            self.click(self.DELETE_BUTTON)
            self.click(self.CONFIRM_DELETE_BUTTON)
            return self.is_success_message_displayed()
        except:
            return False
    
    def search_product(self, product_name: str):
        """Поиск товара по названию"""
        self.type_text(self.SEARCH_INPUT, product_name)
        self.click(self.SEARCH_BUTTON)


class ProductFormPage(BasePage):
    """Форма создания/редактирования товара"""
    
    PAGE_LOADING_INDICATOR = (By.ID, "name")
    
    PRODUCT_NAME_INPUT = (By.ID, "name")
    PRODUCT_PRICE_INPUT = (By.ID, "price")
    PRODUCT_QUANTITY_INPUT = (By.ID, "quantity")
    STATUS_TOGGLE = (By.CSS_SELECTOR, "label.switch-label")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button#product_form_submit_btn")
    
    def create_product(self, name: str, price: str = "100.00", 
                      quantity: str = "10", description: str = "Test description"):
        """Создать товар с указанными параметрами"""
        self.type_text(self.PRODUCT_NAME_INPUT, name)
        self.type_text(self.PRODUCT_PRICE_INPUT, price)
        self.type_text(self.PRODUCT_QUANTITY_INPUT, quantity)
        self.click(self.SAVE_BUTTON)
        
        return ProductListPage(self.driver, self.base_url)