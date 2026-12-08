import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from data.test_data import TestData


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
    
    @allure.step("Нажать кнопку 'Добавить новый товар'")
    def click_add_new_product(self):
        self._log("Нажатие кнопки 'Добавить новый товар'")
        self.click(self.ADD_NEW_PRODUCT_BUTTON)
        return ProductFormPage(self.driver, self.base_url)
    
    @allure.step("Получить количество товаров в списке")
    def get_product_count(self) -> int:
        count = len(self.find_elements(self.PRODUCT_ROWS))
        self._log(f"Количество товаров: {count}")
        return count
    
    @allure.step("Проверить отображение сообщения об успехе")
    def is_success_message_displayed(self) -> bool:
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    
    @allure.step("Получить текст сообщения об успехе")
    def get_success_message_text(self) -> str:
        return self.get_text(self.SUCCESS_MESSAGE)
    
    @allure.step("Нажать удаление на первом товаре")
    def click_delete_on_first_product(self):
        self._log("Нажатие кнопки удаления на первом товаре")
        self.click(self.DELETE_BUTTON)
        return self
    
    @allure.step("Подтвердить удаление товара")
    def confirm_deletion(self):
        self._log("Подтверждение удаления")
        self.click(self.CONFIRM_DELETE_BUTTON)
        return self
    
    @allure.step("Поиск товара по названию")
    def search_product(self, product_name: str):
        self._log(f"Поиск товара: {product_name}")
        self.type_text(self.SEARCH_INPUT, product_name)
        self.click(self.SEARCH_BUTTON)
        return self


class ProductFormPage(BasePage):
    """Форма создания товара"""
    
    PAGE_LOADING_INDICATOR = (By.ID, "name")
    
    PRODUCT_NAME_INPUT = (By.ID, "name")
    PRODUCT_PRICE_INPUT = (By.ID, "price")
    PRODUCT_QUANTITY_INPUT = (By.ID, "quantity")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button#product_form_submit_btn")
    
    @allure.step("Создать товар: {name}")
    def create_product(self, name: str, price: str = "100.00", 
                      quantity: str = "10"):
        self._log(f"Создание товара: {name}, цена={price}, количество={quantity}")
        self.type_text(self.PRODUCT_NAME_INPUT, name)
        self.type_text(self.PRODUCT_PRICE_INPUT, price)
        self.type_text(self.PRODUCT_QUANTITY_INPUT, quantity)
        self._log("Сохранение товара")
        self.click(self.SAVE_BUTTON)
        
        return ProductListPage(self.driver, self.base_url)