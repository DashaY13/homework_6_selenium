import allure
import pytest
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage
from pages.currency_page import CurrencyPage
from pages.catalog_page import CatalogPage
from data.test_data import TestData
from services.logger import logger


@allure.epic("PrestaShop User")
@allure.feature("Пользовательские сценарии")
class TestUserScenarios:
    """Пользовательские сценарии"""
    
    @pytest.fixture
    def random_user_data(self):
        return TestData.generate_user_data()
    
    @allure.title("Регистрация нового пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_user_registration(self, driver, base_url, random_user_data):
        """Проверка успешной регистрации пользователя"""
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
        logger.info(f"Пользователь {random_user_data['email']} успешно зарегистрирован")
    
    @allure.title("Регистрация без GDPR")
    @allure.severity(allure.severity_level.NORMAL)
    def test_registration_without_gdpr_fails(self, driver, base_url, random_user_data):
        """Проверка ошибки при регистрации без принятия GDPR"""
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
        logger.info("Ошибка GDPR успешно получена при регистрации без согласия")
    
    @allure.title("Переключение валют на главной странице")
    @allure.severity(allure.severity_level.NORMAL)
    def test_currency_switch_changes_prices_on_main_page(self, driver, base_url):
        """Проверка изменения цен при переключении валют на главной"""
        main_page = MainPage(driver, base_url)
        main_page.open_main_page()
        
        currency_page = CurrencyPage(driver, base_url)
        initial_currency = currency_page.get_current_currency()
        prices_before = currency_page.get_all_prices()
        logger.info(f"Исходная валюта: {initial_currency}")
        
        currency_page.switch_currency("USD")
        
        current_currency = currency_page.get_current_currency()
        assert current_currency == "USD", f"Валюта не переключилась на USD. Текущая: {current_currency}"
        
        prices_after = currency_page.get_all_prices()
        assert prices_before != prices_after, "Цены не изменились после переключения на USD"
        logger.info("Валюты успешно переключены с EUR на USD, цены изменились")
        
        if initial_currency != "USD":
            currency_page.switch_currency(initial_currency)
    
    @allure.title("Переключение валют в каталоге")
    @allure.severity(allure.severity_level.NORMAL)
    def test_currency_switch_works_in_catalog(self, driver, base_url):
        """Проверка изменения цен при переключении валют в каталоге"""
        catalog_page = CatalogPage(driver, base_url)
        catalog_page.open_art_catalog()
        
        currency_page = CurrencyPage(driver, base_url)
        initial_currency = currency_page.get_current_currency()
        prices_before = currency_page.get_all_prices()
        
        currency_page.switch_currency("USD")
        
        current_currency = currency_page.get_current_currency()
        assert current_currency == "USD", f"Валюта не переключилась на USD. Текущая: {current_currency}"
        
        prices_after = currency_page.get_all_prices()
        assert prices_before != prices_after, "Цены не изменились в каталоге"
        logger.info("Валюты успешно переключены в каталоге, цены изменились")
        
        if initial_currency != "USD":
            currency_page.switch_currency(initial_currency)
    
    @allure.title("Многократное переключение валют")
    @allure.severity(allure.severity_level.NORMAL)
    def test_multiple_currency_switches_return_to_original(self, driver, base_url):
        """Проверка возврата цен после многократного переключения валют"""
        main_page = MainPage(driver, base_url)
        main_page.open_main_page()
        
        currency_page = CurrencyPage(driver, base_url)
        initial_currency = currency_page.get_current_currency()
        prices_initial = currency_page.get_all_prices()
        logger.info(f"Начальная валюта: {initial_currency}")
        
        # Переключаем на USD
        currency_page.switch_currency("USD")
        assert currency_page.get_current_currency() == "USD"
        prices_usd = currency_page.get_all_prices()
        assert prices_initial != prices_usd
        logger.info("Успешное переключение на USD")
        
        # Переключаем на PLN
        currency_page.switch_currency("PLN")
        assert currency_page.get_current_currency() == "PLN"
        prices_pln = currency_page.get_all_prices()
        assert prices_usd != prices_pln
        logger.info("Успешное переключение на PLN")
        
        # Возвращаемся в исходную
        currency_page.switch_currency(initial_currency)
        assert currency_page.get_current_currency() == initial_currency
        prices_final = currency_page.get_all_prices()
        assert prices_initial == prices_final
        logger.info(f"Успешное возвращение к исходной валюте {initial_currency}")