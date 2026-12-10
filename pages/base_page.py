from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from typing import List, Tuple
from services.logger import logger


class BasePage:
    """Базовый класс для всех страниц. Отвечает только за работу с веб-страницей."""
    
    PAGE_LOADING_INDICATOR = None
    
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)
        self.short_wait = WebDriverWait(driver, 3)
    
    def open(self, url=""):
        """Открыть страницу"""
        full_url = f"{self.base_url}{url}"
        logger.info(f"Открытие страницы: {full_url}")
        self.driver.get(full_url)
        self._wait_for_page_load()
    
    def _wait_for_page_load(self):
        """Дождаться загрузки страницы"""
        if self.PAGE_LOADING_INDICATOR:
            self._wait_for_element_present(self.PAGE_LOADING_INDICATOR)
    
    def _wait_for_element_present(self, locator: Tuple) -> WebElement:
        """Ожидание присутствия элемента в DOM"""
        logger.debug(f"Ожидание элемента: {locator}")
        return self.wait.until(
            EC.presence_of_element_located(locator),
            message=f"Элемент {locator} не появился в DOM"
        )
    
    def _wait_for_element_visible(self, locator: Tuple) -> WebElement:
        """Ожидание видимости элемента"""
        logger.debug(f"Ожидание видимости элемента: {locator}")
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Элемент {locator} не стал видимым"
        )
    
    def _wait_for_element_clickable(self, locator: Tuple) -> WebElement:
        """Ожидание кликабельности элемента"""
        logger.debug(f"Ожидание кликабельности элемента: {locator}")
        return self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Элемент {locator} не стал кликабельным"
        )
    
    def _wait_for_element_staleness(self, element: WebElement):
        """Ожидание устаревания элемента"""
        logger.debug("Ожидание устаревания элемента")
        self.wait.until(
            EC.staleness_of(element),
            message=f"Элемент не устарел"
        )
    
    def _wait_for_url_change(self, current_url: str):
        """Ожидание изменения URL"""
        logger.debug(f"Ожидание изменения URL с {current_url}")
        self.wait.until(
            lambda driver: driver.current_url != current_url,
            message="URL не изменился"
        )
    
    def find_element(self, locator: Tuple) -> WebElement:
        """Найти видимый элемент"""
        logger.debug(f"Поиск элемента: {locator}")
        try:
            element = self._wait_for_element_visible(locator)
            logger.debug(f"Элемент найден: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Элемент не найден: {locator}")
            self._save_screenshot(f"element_not_visible_{locator[1]}")
            raise
    
    def find_clickable_element(self, locator: Tuple) -> WebElement:
        """Найти кликабельный элемент"""
        logger.debug(f"Поиск кликабельного элемента: {locator}")
        try:
            element = self._wait_for_element_clickable(locator)
            logger.debug(f"Кликабельный элемент найден: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Кликабельный элемент не найден: {locator}")
            self._save_screenshot(f"element_not_clickable_{locator[1]}")
            raise
    
    def find_elements(self, locator: Tuple) -> List[WebElement]:
        """Найти все видимые элементы"""
        logger.debug(f"Поиск всех элементов: {locator}")
        self._wait_for_element_present(locator)
        elements = self.driver.find_elements(*locator)
        logger.debug(f"Найдено элементов: {len(elements)}")
        return elements
    
    def is_element_present(self, locator: Tuple) -> bool:
        """Проверить присутствие элемента"""
        logger.debug(f"Проверка присутствия элемента: {locator}")
        try:
            self.short_wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def is_element_visible(self, locator: Tuple) -> bool:
        """Проверить видимость элемента"""
        logger.debug(f"Проверка видимости элемента: {locator}")
        try:
            self.short_wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def get_text(self, locator: Tuple) -> str:
        """Получить текст элемента"""
        text = self.find_element(locator).text
        logger.debug(f"Текст элемента: '{text}'")
        return text
    
    def click(self, locator: Tuple):
        """Кликнуть по элементу"""
        logger.debug(f"Клик по элементу: {locator}")
        self.find_clickable_element(locator).click()
        logger.debug(f"Клик выполнен: {locator}")
    
    def type_text(self, locator: Tuple, text: str):
        """Ввести текст в поле"""
        logger.debug(f"Ввод текста '{text}' в поле: {locator}")
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        logger.debug(f"Текст введен: '{text}'")
    
    def _save_screenshot(self, name: str):
        """Сохранить скриншот (только для отладки, не в Allure)"""
        import os
        from datetime import datetime
        
        screenshot_dir = "screenshots"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{screenshot_dir}/{name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        logger.info(f"Скриншот сохранен: {filename}")