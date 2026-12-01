import pytest
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage
from pages.currency_page import CurrencyPage
from pages.catalog_page import CatalogPage
from data.test_data import TestData


class TestUserScenarios:
    """Пользовательские сценарии"""
    
    @pytest.fixture
    def random_user_data(self):
        """Фикстура с данными нового пользователя"""
        return TestData.generate_user_data()
    
    def test_user_registration(self, driver, base_url, random_user_data):
        page = RegistrationPage(driver, base_url)
        page.open_registration_page()
        
        page.fill_registration_form(
            first_name=random_user_data["first_name"],
            last_name=random_user_data["last_name"],
            email=random_user_data["email"],
            password=random_user_data["password"]
        ).accept_privacy_policies().submit_registration()
        
        is_registered = page.is_registration_successful()
        assert is_registered, f"Регистрация не удалась. Ошибки: {page.get_error_messages()}"
    
    def test_registration_without_gdpr_fails(self, driver, base_url, random_user_data):
        page = RegistrationPage(driver, base_url)
        page.open_registration_page()
        
        page.fill_registration_form(
            first_name=random_user_data["first_name"],
            last_name=random_user_data["last_name"],
            email=random_user_data["email"],
            password=random_user_data["password"]
        ).submit_registration()
        
        error_messages = page.get_error_messages()
        has_gdpr_error = any("gdpr" in msg.lower() for msg in error_messages)
        assert has_gdpr_error, f"Ожидалась ошибка GDPR. Получено: {error_messages}"
    
    def test_currency_switch_changes_prices_on_main_page(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open_main_page()
        
        currency_page = CurrencyPage(driver, base_url)
        initial_currency = currency_page.get_current_currency()
        
        prices_before = currency_page.get_all_prices()
        currency_page.switch_currency("USD")
        prices_after = currency_page.get_all_prices()
        
        assert prices_before != prices_after, "Цены не изменились после переключения на USD"
        assert currency_page.get_current_currency() == "USD", \
            f"Валюта не переключилась на USD. Текущая: {currency_page.get_current_currency()}"
    
    def test_currency_switch_works_in_catalog(self, driver, base_url):
        catalog_page = CatalogPage(driver, base_url)
        catalog_page.open_art_catalog()
        
        currency_page = CurrencyPage(driver, base_url)
        prices_before = currency_page.get_all_prices()
        
        currency_page.switch_currency("USD")
        prices_after = currency_page.get_all_prices()
        
        assert prices_before != prices_after, "Цены не изменились в каталоге"
    
    def test_multiple_currency_switches_return_to_original(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open_main_page()
        
        currency_page = CurrencyPage(driver, base_url)
        initial_currency = currency_page.get_current_currency()
        prices_initial = currency_page.get_all_prices()
        
        # Переключаем на USD и проверяем
        currency_page.switch_currency("USD")
        assert currency_page.get_current_currency() == "USD"
        prices_usd = currency_page.get_all_prices()
        assert prices_initial != prices_usd, "Цены не изменились на USD"
        
        # Переключаем на PLN и проверяем
        currency_page.switch_currency("PLN")
        assert currency_page.get_current_currency() == "PLN"
        prices_pln = currency_page.get_all_prices()
        assert prices_usd != prices_pln, "Цены не изменились на PLN"
        
        # Возвращаемся в исходную валюту
        currency_page.switch_currency(initial_currency)
        prices_final = currency_page.get_all_prices()
        assert prices_initial == prices_final, "Цены не вернулись к исходным"