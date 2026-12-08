import logging
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from typing import List, Tuple
from datetime import datetime


class BasePage:
    """Базовый класс для всех страниц с логированием и Allure"""
    
    PAGE_LOADING_INDICATOR = None
    
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)
        self.short_wait = WebDriverWait(driver, 3)
        self.logger = logging.getLogger(type(self).__name__)
        self.logger.setLevel(logging.INFO)
        
        # Создаем обработчик для вывода в консоль
        if not self.logger.handlers:
            ch = logging.StreamHandler()
            ch.setLevel(logging.INFO)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            ch.setFormatter(formatter)
            self.logger.addHandler(ch)
    
    def _log(self, message: str, level: str = "info"):
        """Логирование сообщения"""
        log_method = getattr(self.logger, level.lower(), self.logger.info)
        log_method(message)
    
    @allure.step("Открыть страницу {url}")
    def open(self, url=""):
        """Открыть страницу и дождаться загрузки"""
        full_url = f"{self.base_url}{url}"
        self._log(f"Открытие страницы: {full_url}")
        self.driver.get(full_url)
        self._wait_for_page_load()
        self._attach_page_source()
    
    @allure.step("Ожидание загрузки страницы")
    def _wait_for_page_load(self):
        """Дождаться загрузки страницы по индикатору"""
        if self.PAGE_LOADING_INDICATOR:
            self._log(f"Ожидание загрузки страницы по индикатору: {self.PAGE_LOADING_INDICATOR}")
            self._wait_for_element_present(self.PAGE_LOADING_INDICATOR)
            self._log("Страница загружена")
    
    @allure.step("Ожидание присутствия элемента {locator}")
    def _wait_for_element_present(self, locator: Tuple) -> WebElement:
        """Ожидание присутствия элемента в DOM"""
        self._log(f"Ожидание элемента: {locator}")
        return self.wait.until(
            EC.presence_of_element_located(locator),
            message=f"Элемент {locator} не появился в DOM"
        )
    
    @allure.step("Ожидание видимости элемента {locator}")
    def _wait_for_element_visible(self, locator: Tuple) -> WebElement:
        """Ожидание видимости элемента"""
        self._log(f"Ожидание видимости элемента: {locator}")
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Элемент {locator} не стал видимым"
        )
    
    @allure.step("Ожидание кликабельности элемента {locator}")
    def _wait_for_element_clickable(self, locator: Tuple) -> WebElement:
        """Ожидание кликабельности элемента"""
        self._log(f"Ожидание кликабельности элемента: {locator}")
        return self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Элемент {locator} не стал кликабельным"
        )
    
    @allure.step("Ожидание устаревания элемента")
    def _wait_for_element_staleness(self, element: WebElement):
        """Ожидание устаревания элемента"""
        self._log("Ожидание устаревания элемента")
        self.wait.until(
            EC.staleness_of(element),
            message=f"Элемент не устарел"
        )
    
    @allure.step("Ожидание изменения URL")
    def _wait_for_url_change(self, current_url: str):
        """Ожидание изменения URL"""
        self._log(f"Ожидание изменения URL с {current_url}")
        self.wait.until(
            lambda driver: driver.current_url != current_url,
            message="URL не изменился"
        )
    
    @allure.step("Найти элемент {locator}")
    def find_element(self, locator: Tuple) -> WebElement:
        """Найти видимый элемент"""
        self._log(f"Поиск элемента: {locator}")
        try:
            element = self._wait_for_element_visible(locator)
            self._log(f"Элемент найден: {locator}")
            return element
        except TimeoutException:
            self._log(f"Элемент не найден: {locator}", "error")
            self._save_screenshot(f"element_not_visible_{locator[1]}")
            raise
    
    @allure.step("Найти кликабельный элемент {locator}")
    def find_clickable_element(self, locator: Tuple) -> WebElement:
        """Найти кликабельный элемент"""
        self._log(f"Поиск кликабельного элемента: {locator}")
        try:
            element = self._wait_for_element_clickable(locator)
            self._log(f"Кликабельный элемент найден: {locator}")
            return element
        except TimeoutException:
            self._log(f"Кликабельный элемент не найден: {locator}", "error")
            self._save_screenshot(f"element_not_clickable_{locator[1]}")
            raise
    
    @allure.step("Найти все элементы {locator}")
    def find_elements(self, locator: Tuple) -> List[WebElement]:
        """Найти все видимые элементы"""
        self._log(f"Поиск всех элементов: {locator}")
        self._wait_for_element_present(locator)
        elements = self.driver.find_elements(*locator)
        self._log(f"Найдено элементов: {len(elements)}")
        return elements
    
    @allure.step("Проверить присутствие элемента {locator}")
    def is_element_present(self, locator: Tuple) -> bool:
        """Проверить присутствие элемента"""
        self._log(f"Проверка присутствия элемента: {locator}")
        try:
            self.short_wait.until(EC.presence_of_element_located(locator))
            self._log(f"Элемент присутствует: {locator}")
            return True
        except TimeoutException:
            self._log(f"Элемент отсутствует: {locator}", "warning")
            return False
    
    @allure.step("Проверить видимость элемента {locator}")
    def is_element_visible(self, locator: Tuple) -> bool:
        """Проверить видимость элемента"""
        self._log(f"Проверка видимости элемента: {locator}")
        try:
            self.short_wait.until(EC.visibility_of_element_located(locator))
            self._log(f"Элемент видим: {locator}")
            return True
        except TimeoutException:
            self._log(f"Элемент не видим: {locator}", "warning")
            return False
    
    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator: Tuple) -> str:
        """Получить текст элемента"""
        self._log(f"Получение текста элемента: {locator}")
        text = self.find_element(locator).text
        self._log(f"Текст элемента: '{text}'")
        return text
    
    @allure.step("Кликнуть по элементу {locator}")
    def click(self, locator: Tuple):
        """Кликнуть по элементу"""
        self._log(f"Клик по элементу: {locator}")
        self.find_clickable_element(locator).click()
        self._log(f"Клик выполнен: {locator}")
    
    @allure.step("Ввести текст '{text}' в поле {locator}")
    def type_text(self, locator: Tuple, text: str):
        """Ввести текст в поле"""
        self._log(f"Ввод текста '{text}' в поле: {locator}")
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        self._log(f"Текст введен: '{text}'")
    
    @allure.step("Сохранить скриншот: {name}")
    def _save_screenshot(self, name: str):
        """Сохранить скриншот"""
        import os
        screenshots_dir = "screenshots"
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{screenshots_dir}/{name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        self._log(f"Скриншот сохранен: {filename}")
        
        # Добавляем скриншот в Allure отчет
        allure.attach.file(
            filename,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
    
    def _attach_page_source(self):
        """Прикрепить HTML страницы к отчету"""
        allure.attach(
            self.driver.page_source,
            name="page_source",
            attachment_type=allure.attachment_type.HTML
        )
    
    def take_screenshot(self, name: str = "screenshot"):
        """Публичный метод для снятия скриншота"""
        self._save_screenshot(name)