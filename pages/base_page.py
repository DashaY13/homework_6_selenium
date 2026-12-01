from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from typing import List, Tuple, Optional


class BasePage:
    """Базовый класс для всех страниц с общими методами"""
    
    # Локатор для определения загрузки страницы (переопределяется в наследниках)
    PAGE_LOADING_INDICATOR = None
    
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)
        self.short_wait = WebDriverWait(driver, 3)
    
    def open(self, url=""):
        """Открыть страницу и дождаться ее загрузки"""
        self.driver.get(f"{self.base_url}{url}")
        self.wait_for_page_load()
    
    def wait_for_page_load(self):
        """Дождаться загрузки страницы по индикатору"""
        if self.PAGE_LOADING_INDICATOR:
            self.wait.until(
                EC.presence_of_element_located(self.PAGE_LOADING_INDICATOR),
                message=f"Страница не загрузилась: не найден элемент {self.PAGE_LOADING_INDICATOR}"
            )
    
    def find_element(self, locator: Tuple) -> WebElement:
        """Найти видимый элемент с явным ожиданием"""
        try:
            return self.wait.until(
                EC.visibility_of_element_located(locator),
                message=f"Элемент {locator} не стал видимым"
            )
        except TimeoutException:
            self._save_screenshot(f"element_not_visible_{locator[1]}")
            raise
    
    def find_clickable_element(self, locator: Tuple) -> WebElement:
        """Найти кликабельный элемент"""
        try:
            return self.wait.until(
                EC.element_to_be_clickable(locator),
                message=f"Элемент {locator} не стал кликабельным"
            )
        except TimeoutException:
            self._save_screenshot(f"element_not_clickable_{locator[1]}")
            raise
    
    def find_elements(self, locator: Tuple) -> List[WebElement]:
        """Найти все видимые элементы"""
        self.wait.until(
            EC.visibility_of_any_elements_located(locator),
            message=f"Элементы {locator} не найдены"
        )
        return self.driver.find_elements(*locator)
    
    def is_element_present(self, locator: Tuple) -> bool:
        """Проверить, что элемент присутствует на странице"""
        try:
            self.short_wait.until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def is_element_visible(self, locator: Tuple) -> bool:
        """Проверить, что элемент видим"""
        try:
            self.short_wait.until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def get_text(self, locator: Tuple) -> str:
        """Получить текст элемента"""
        return self.find_element(locator).text
    
    def click(self, locator: Tuple):
        """Кликнуть по элементу"""
        self.find_clickable_element(locator).click()
    
    def type_text(self, locator: Tuple, text: str):
        """Ввести текст в поле"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def _save_screenshot(self, name: str):
        """Сохранить скриншот для отладки"""
        import os
        screenshots_dir = "screenshots"
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)
        self.driver.save_screenshot(f"{screenshots_dir}/{name}.png")