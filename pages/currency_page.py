from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class CurrencyPage(BasePage):
    """Работа с переключением валют"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "div#_desktop_currency_selector")
    
    CURRENCY_DROPDOWN = (By.CSS_SELECTOR, "div#_desktop_currency_selector")
    CURRENCY_OPTIONS = (By.CSS_SELECTOR, "div#_desktop_currency_selector ul li")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "span.price")
    
    def open_currency_dropdown(self):
        """Открыть список валют"""
        self.click(self.CURRENCY_DROPDOWN)
        self.wait.until(
            EC.visibility_of_element_located(self.CURRENCY_OPTIONS)
        )
    
    def switch_currency(self, currency_code: str):
        """
        Переключить валюту
        :param currency_code: EUR, USD или PLN
        """
        self.open_currency_dropdown()
        
        currency_option = (By.CSS_SELECTOR, f"a[href*='currency={self._get_currency_id(currency_code)}']")
        self.click(currency_option)
        
        # Ждем изменения цен (ожидаем, что старая цена исчезла)
        self.wait.until(
            EC.staleness_of(self.find_element(self.PRODUCT_PRICES))
        )
        self.wait.until(
            EC.visibility_of_all_elements_located(self.PRODUCT_PRICES)
        )
    
    def _get_currency_id(self, currency_code: str) -> str:
        """Получить ID валюты по коду"""
        currency_ids = {
            "EUR": "1",
            "USD": "2", 
            "PLN": "3"
        }
        return currency_ids.get(currency_code.upper(), "1")
    
    def get_all_prices(self) -> list:
        """Получить список цен"""
        return [price.text for price in self.find_elements(self.PRODUCT_PRICES) if price.text]
    
    def get_current_currency(self) -> str:
        """Определить текущую валюту по символу в первой цене"""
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