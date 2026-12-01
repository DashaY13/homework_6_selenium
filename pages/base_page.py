from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from typing import List, Tuple


class BasePage:
    """Базовый класс для всех страниц"""
    
    PAGE_LOADING_INDICATOR = None
    
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)
        self.short_wait = WebDriverWait(driver, 3)
    
    def open(self, url=""):
        """Открыть страницу и дождаться загрузки"""
        self.driver.get(f"{self.base_url}{url}")
        self._wait_for_page_load()
    
    def _wait_for_page_load(self):
        """Дождаться загрузки страницы по индикатору (вынесено в отдельный метод)"""
        if self.PAGE_LOADING_INDICATOR:
            self._wait_for_element_present(self.PAGE_LOADING_INDICATOR)
    
    def _wait_for_element_present(self, locator: Tuple) -> WebElement:
        """Ожидание присутствия элемента в DOM (вынесено из явных вызовов wait.until)"""
        return self.wait.until(
            EC.presence_of_element_located(locator),
            message=f"Элемент {locator} не появился в DOM"
        )
    
    def _wait_for_element_visible(self, locator: Tuple) -> WebElement:
        """Ожидание видимости элемента (вынесено из явных вызовов wait.until)"""
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Элемент {locator} не стал видимым"
        )
    
    def _wait_for_element_clickable(self, locator: Tuple) -> WebElement:
        """Ожидание кликабельности элемента (вынесено из явных вызовов wait.until)"""
        return self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Элемент {locator} не стал кликабельным"
        )
    
    def _wait_for_element_staleness(self, element: WebElement):
        """Ожидание устаревания элемента (вынесено из явных вызовов wait.until)"""
        self.wait.until(
            EC.staleness_of(element),
            message=f"Элемент {element} не устарел"
        )
    
    def _wait_for_url_change(self, current_url: str):
        """Ожидание изменения URL"""
        self.wait.until(
            lambda driver: driver.current_url != current_url,
            message="URL не изменился"
        )
    
    def find_element(self, locator: Tuple) -> WebElement:
        """Найти видимый элемент"""
        try:
            return self._wait_for_element_visible(locator)
        except TimeoutException:
            self._save_screenshot(f"element_not_visible_{locator[1]}")
            raise
    
    def find_clickable_element(self, locator: Tuple) -> WebElement:
        """Найти кликабельный элемент"""
        try:
            return self._wait_for_element_clickable(locator)
        except TimeoutException:
            self._save_screenshot(f"element_not_clickable_{locator[1]}")
            raise
    
    def find_elements(self, locator: Tuple) -> List[WebElement]:
        """Найти все видимые элементы"""
        self._wait_for_element_present(locator)
        return self.driver.find_elements(*locator)
    
    def is_element_present(self, locator: Tuple) -> bool:
        """Проверить присутствие элемента"""
        try:
            self.short_wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def is_element_visible(self, locator: Tuple) -> bool:
        """Проверить видимость элемента"""
        try:
            self.short_wait.until(EC.visibility_of_element_located(locator))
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
        """Сохранить скриншот"""
        import os
        screenshots_dir = "screenshots"
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)
        self.driver.save_screenshot(f"{screenshots_dir}/{name}.png")