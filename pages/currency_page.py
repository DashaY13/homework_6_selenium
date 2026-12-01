from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC  # Импорт в начале
from pages.base_page import BasePage


class CurrencyPage(BasePage):
    """Работа с переключением валют"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "div#_desktop_currency_selector")
    
    CURRENCY_DROPDOWN = (By.CSS_SELECTOR, "div#_desktop_currency_selector")
    CURRENCY_OPTIONS = (By.CSS_SELECTOR, "div#_desktop_currency_selector ul li")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "span.price")
    
    def open_currency_dropdown(self):
        """Открыть список валют (метод действия)"""
        self.click(self.CURRENCY_DROPDOWN)
        self._wait_for_element_visible(self.CURRENCY_OPTIONS)
    
    def switch_currency(self, currency_code: str):
        """
        Переключить валюту (метод действия)
        Сначала запоминаем старые цены, потом переключаем, потом ждём обновления
        """
        self.open_currency_dropdown()
        
        currency_id = self._get_currency_id(currency_code)
        currency_option = (By.CSS_SELECTOR, f"a[href*='currency={currency_id}']")
        
        # Запоминаем старые цены ДО переключения
        old_prices = self.find_elements(self.PRODUCT_PRICES)
        
        # Переключаем валюту
        self.click(currency_option)
        
        # Ждём, когда СТАРЫЕ цены устареют (они были найдены ДО клика)
        for price_element in old_prices:
            try:
                self._wait_for_element_staleness(price_element)
                break  # Достаточно, чтобы хотя бы один элемент устарел
            except:
                continue
        
        # Ждём появления НОВЫХ цен
        self._wait_for_element_visible(self.PRODUCT_PRICES)
    
    def _get_currency_id(self, currency_code: str) -> str:
        """Получить ID валюты"""
        currency_ids = {"EUR": "1", "USD": "2", "PLN": "3"}
        return currency_ids.get(currency_code.upper(), "1")
    
    def get_all_prices(self) -> list:
        """Получить список цен (метод проверки)"""
        return [price.text for price in self.find_elements(self.PRODUCT_PRICES) if price.text]
    
    def get_current_currency(self) -> str:
        """Определить текущую валюту по символу (метод проверки)"""
        prices = self.get_all_prices()
        if not prices:
            return "UNKNOWN"
        
        first_price = prices[0]
        if '€' in first_price:
            return "EUR"
        elif '$' in first_price:
            return "USD"
        elif 'zł' in first_price:
            return "PLN"
        return "UNKNOWN"