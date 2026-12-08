import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CurrencyPage(BasePage):
    """Работа с переключением валют"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "div#_desktop_currency_selector")
    
    CURRENCY_DROPDOWN = (By.CSS_SELECTOR, "div#_desktop_currency_selector")
    CURRENCY_OPTIONS = (By.CSS_SELECTOR, "div#_desktop_currency_selector ul li")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "span.price")
    
    @allure.step("Открыть список валют")
    def open_currency_dropdown(self):
        self._log("Открытие списка валют")
        self.click(self.CURRENCY_DROPDOWN)
        self._wait_for_element_visible(self.CURRENCY_OPTIONS)
        self._log("Список валют открыт")
    
    @allure.step("Переключить валюту на {currency_code}")
    def switch_currency(self, currency_code: str):
        self._log(f"Переключение валюты на {currency_code}")
        self.open_currency_dropdown()
        
        currency_id = self._get_currency_id(currency_code)
        currency_option = (By.CSS_SELECTOR, f"a[href*='currency={currency_id}']")
        
        # Запоминаем старые цены ДО переключения
        old_prices = self.find_elements(self.PRODUCT_PRICES)
        
        # Переключаем валюту
        self.click(currency_option)
        self._log(f"Клик по опции {currency_code}")
        
        # Ждём, когда СТАРЫЕ цены устареют
        for price_element in old_prices:
            try:
                self._wait_for_element_staleness(price_element)
                break
            except:
                continue
        
        # Ждём появления НОВЫХ цен
        self._wait_for_element_visible(self.PRODUCT_PRICES)
        self._log(f"Валюта переключена на {currency_code}")
    
    def _get_currency_id(self, currency_code: str) -> str:
        currency_ids = {"EUR": "1", "USD": "2", "PLN": "3"}
        return currency_ids.get(currency_code.upper(), "1")
    
    @allure.step("Получить список цен")
    def get_all_prices(self) -> list:
        self._log("Получение списка цен")
        prices = [price.text for price in self.find_elements(self.PRODUCT_PRICES) if price.text]
        self._log(f"Получено цен: {len(prices)}")
        return prices
    
    @allure.step("Определить текущую валюту")
    def get_current_currency(self) -> str:
        prices = self.get_all_prices()
        if not prices:
            return "UNKNOWN"
        
        first_price = prices[0]
        if '€' in first_price:
            currency = "EUR"
        elif '$' in first_price:
            currency = "USD"
        elif 'zł' in first_price:
            currency = "PLN"
        else:
            currency = "UNKNOWN"
        
        self._log(f"Текущая валюта: {currency}")
        return currency