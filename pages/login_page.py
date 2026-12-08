import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Страница логина"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "form#login_form")
    
    EMAIL_INPUT = (By.CSS_SELECTOR, "input#email")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input#passwd")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button#submit_login")
    LOGIN_FORM = (By.CSS_SELECTOR, "form#login_form")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "div.alert-danger")
    FORGOT_PASSWORD_LINK = (By.CSS_SELECTOR, "a[href*='password']")
    LOGO = (By.CSS_SELECTOR, "img[alt='PrestaShop']")
    
    def __init__(self, driver, base_url, login_url="/administration"):
        super().__init__(driver, base_url)
        self.login_url = login_url
    
    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self._log(f"Открытие страницы логина: {self.login_url}")
        self.open(self.login_url)
    
    @allure.step("Проверить отображение формы логина")
    def is_login_form_displayed(self) -> bool:
        return self.is_element_visible(self.LOGIN_FORM)
    
    @allure.step("Проверить отображение поля email")
    def is_email_input_displayed(self) -> bool:
        return self.is_element_visible(self.EMAIL_INPUT)
    
    @allure.step("Проверить отображение поля пароля")
    def is_password_input_displayed(self) -> bool:
        return self.is_element_visible(self.PASSWORD_INPUT)
    
    @allure.step("Проверить отображение кнопки логина")
    def is_login_button_displayed(self) -> bool:
        return self.is_element_visible(self.LOGIN_BUTTON)
    
    @allure.step("Проверить отображение логотипа")
    def is_logo_displayed(self) -> bool:
        return self.is_element_visible(self.LOGO)
    
    @allure.step("Заполнить форму логина")
    def fill_login_form(self, email: str, password: str):
        self._log(f"Заполнение формы логина: email={email}")
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self._log("Форма логина заполнена")
        return self
    
    @allure.step("Нажать кнопку логина")
    def click_login_button(self):
        current_url = self.driver.current_url
        self._log("Нажатие кнопки логина")
        self.click(self.LOGIN_BUTTON)
        self._wait_for_url_change(current_url)
        self._log("Кнопка логина нажата")
        return self
    
    @allure.step("Проверить отображение ошибки логина")
    def is_login_error_displayed(self) -> bool:
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    @allure.step("Получить текст ошибки логина")
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE) if self.is_login_error_displayed() else ""