import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegistrationPage(BasePage):
    """Страница регистрации пользователя"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "h1.h1")
    
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input#field-firstname")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input#field-lastname")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input#field-email")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input#field-password")
    GDPR_CHECKBOX = (By.CSS_SELECTOR, "input[name='psgdpr']")
    CUSTOMER_PRIVACY_CHECKBOX = (By.CSS_SELECTOR, "input[name='customer_privacy']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[data-link-action='save-customer']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "div.alert-success")
    ERROR_MESSAGES = (By.CSS_SELECTOR, "div.alert-danger")
    
    @allure.step("Открыть страницу регистрации")
    def open_registration_page(self):
        self._log("Открытие страницы регистрации")
        self.open("/registration")
    
    @allure.step("Заполнить форму регистрации")
    def fill_registration_form(self, first_name: str, last_name: str, 
                              email: str, password: str):
        self._log(f"Заполнение формы регистрации: {first_name} {last_name}, email={email}")
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self._log("Форма регистрации заполнена")
        return self
    
    @allure.step("Принять политики конфиденциальности")
    def accept_privacy_policies(self):
        self._log("Принятие политик конфиденциальности")
        self.click(self.GDPR_CHECKBOX)
        self.click(self.CUSTOMER_PRIVACY_CHECKBOX)
        self._log("Политики приняты")
        return self
    
    @allure.step("Отправить форму регистрации")
    def submit_registration(self):
        self._log("Отправка формы регистрации")
        self.click(self.SUBMIT_BUTTON)
        self._log("Форма отправлена")
        return self
    
    @allure.step("Проверить успешность регистрации")
    def is_registration_successful(self) -> bool:
        success = self.is_element_visible(self.SUCCESS_MESSAGE)
        self._log(f"Регистрация {'успешна' if success else 'не удалась'}")
        return success
    
    @allure.step("Получить сообщения об ошибках")
    def get_error_messages(self) -> list:
        if self.is_element_present(self.ERROR_MESSAGES):
            errors = [error.text for error in self.find_elements(self.ERROR_MESSAGES)]
            self._log(f"Ошибки: {errors}")
            return errors
        return []
    
    @allure.step("Проверить отображение поля имени")
    def is_first_name_input_displayed(self) -> bool:
        return self.is_element_visible(self.FIRST_NAME_INPUT)
    
    @allure.step("Проверить отображение поля фамилии")
    def is_last_name_input_displayed(self) -> bool:
        return self.is_element_visible(self.LAST_NAME_INPUT)
    
    @allure.step("Проверить отображение поля email")
    def is_email_input_displayed(self) -> bool:
        return self.is_element_visible(self.EMAIL_INPUT)
    
    @allure.step("Проверить отображение поля пароля")
    def is_password_input_displayed(self) -> bool:
        return self.is_element_visible(self.PASSWORD_INPUT)
    
    @allure.step("Проверить отображение кнопки отправки")
    def is_submit_button_displayed(self) -> bool:
        return self.is_element_visible(self.SUBMIT_BUTTON)