import allure
import pytest
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage
from pages.currency_page import CurrencyPage
from pages.catalog_page import CatalogPage
from data.test_data import TestData


@allure.epic("PrestaShop User")
@allure.feature("Пользовательские сценарии")
class TestUserScenarios:
    """Пользовательские сценарии"""
    
    @pytest.fixture
    def random_user_data(self):
        return TestData.generate_user_data()
    
    @allure.story("Регистрация")
    @allure.title("Тест успешной регистрации пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_user_registration(self, driver, base_url, random_user_data):
        page = RegistrationPage(driver, base_url)
        page.open_registration_page()
        
        with allure.step("Заполнение формы регистрации"):
            page.fill_registration_form(
                first_name=random_user_data["first_name"],
                last_name=random_user_data["last_name"],
                email=random_user_data["email"],
                password=random_user_data["password"]
            ).accept_privacy_policies().submit_registration()
        
        with allure.step("Проверка успешной регистрации"):
            is_registered = page.is_registration_successful()
            assert is_registered, f"Регистрация не удалась. Ошибки: {page.get_error_messages()}"
    
    @allure.story("Регистрация")
    @allure.title("Тест регистрации без принятия GDPR")
    @allure.severity(allure.severity_level.NORMAL)
    def test_registration_without_gdpr_fails(self, driver, base_url, random_user_data):
        page = RegistrationPage(driver, base_url)
        page.open_registration_page()
        
        with allure.step("Заполнение формы без принятия GDPR"):
            page.fill_registration_form(
                first_name=random_user_data["first_name"],
                last_name=random_user_data["last_name"],
                email=random_user_data["email"],
                password=random_user_data["password"]
            ).submit_registration()
        
        with allure.step("Проверка ошибки GDPR"):
            error_messages = page.get_error_messages()
            has_gdpr_error = any("gdpr" in msg.lower() for msg in error_messages)
            assert has_gdpr_error, f"Ожидалась ошибка GDPR. Получено: {error_messages}"
    
    @allure.story("Валюты")
    @allure.title("Тест переключения валют на главной странице")
    @allure.severity(allure.severity_level.NORMAL)
    def test_currency_switch_changes_prices_on_main_page(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open_main_page()
        
        currency_page = CurrencyPage(driver, base_url)
        
        with allure.step("Запоминание исходной валюты"):
            initial_currency = currency_page.get_current_currency()
            prices_before = currency_page.get_all_prices()
        
        with allure.step("Переключение на USD"):
            currency_page.switch_currency("USD")
        
        with allure.step("Проверка изменения валюты"):
            current_currency = currency_page.get_current_currency()
            assert current_currency == "USD", f"Валюта не переключилась на USD. Текущая: {current_currency}"
        
        with allure.step("Проверка изменения цен"):
            prices_after = currency_page.get_all_prices()
            assert prices_before != prices_after, "Цены не изменились после переключения на USD"
        
        with allure.step("Возврат к исходной валюте"):
            if initial_currency != "USD":
                currency_page.switch_currency(initial_currency)
    
    @allure.story("Валюты")
    @allure.title("Тест переключения валют в каталоге")
    @allure.severity(allure.severity_level.NORMAL)
    def test_currency_switch_works_in_catalog(self, driver, base_url):
        catalog_page = CatalogPage(driver, base_url)
        catalog_page.open_art_catalog()
        
        currency_page = CurrencyPage(driver, base_url)
        
        with allure.step("Запоминание исходных цен"):
            initial_currency = currency_page.get_current_currency()
            prices_before = currency_page.get_all_prices()
        
        with allure.step("Переключение на USD"):
            currency_page.switch_currency("USD")
        
        with allure.step("Проверка изменения валюты"):
            current_currency = currency_page.get_current_currency()
            assert current_currency == "USD", f"Валюта не переключилась на USD. Текущая: {current_currency}"
        
        with allure.step("Проверка изменения цен"):
            prices_after = currency_page.get_all_prices()
            assert prices_before != prices_after, "Цены не изменились в каталоге"
        
        with allure.step("Возврат к исходной валюте"):
            if initial_currency != "USD":
                currency_page.switch_currency(initial_currency)
    
    @allure.story("Валюты")
    @allure.title("Тест многократного переключения валют")
    @allure.severity(allure.severity_level.NORMAL)
    def test_multiple_currency_switches_return_to_original(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open_main_page()
        
        currency_page = CurrencyPage(driver, base_url)
        
        with allure.step("Запоминание исходной валюты и цен"):
            initial_currency = currency_page.get_current_currency()
            prices_initial = currency_page.get_all_prices()
        
        with allure.step("Переключение на USD и проверка"):
            currency_page.switch_currency("USD")
            assert currency_page.get_current_currency() == "USD", "Валюта не переключилась на USD"
            prices_usd = currency_page.get_all_prices()
            assert prices_initial != prices_usd, "Цены не изменились на USD"
        
        with allure.step("Переключение на PLN и проверка"):
            currency_page.switch_currency("PLN")
            assert currency_page.get_current_currency() == "PLN", "Валюта не переключилась на PLN"
            prices_pln = currency_page.get_all_prices()
            assert prices_usd != prices_pln, "Цены не изменились на PLN"
        
        with allure.step("Возврат к исходной валюте и проверка"):
            currency_page.switch_currency(initial_currency)
            assert currency_page.get_current_currency() == initial_currency, \
                f"Валюта не вернулась к {initial_currency}. Текущая: {currency_page.get_current_currency()}"
            
            prices_final = currency_page.get_all_prices()
            assert prices_initial == prices_final, "Цены не вернулись к исходным"