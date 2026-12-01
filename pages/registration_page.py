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
    
    def open_registration_page(self):
        """Открыть страницу регистрации"""
        self.open("/registration")
    
    def fill_registration_form(self, first_name: str, last_name: str, 
                              email: str, password: str):
        """Заполнить форму регистрации (метод действия)"""
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        return self
    
    def accept_privacy_policies(self):
        """Принять политики (метод действия)"""
        self.click(self.GDPR_CHECKBOX)
        self.click(self.CUSTOMER_PRIVACY_CHECKBOX)
        return self
    
    def submit_registration(self):
        """Отправить форму (метод действия)"""
        self.click(self.SUBMIT_BUTTON)
        return self
    
    def is_registration_successful(self) -> bool:
        """Проверить успешность регистрации (метод проверки)"""
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    
    def get_error_messages(self) -> list:
        """Получить ошибки (метод проверки)"""
        if self.is_element_present(self.ERROR_MESSAGES):
            return [error.text for error in self.find_elements(self.ERROR_MESSAGES)]
        return []
    
    def is_first_name_input_displayed(self) -> bool:
        """Проверить отображение поля имени"""
        return self.is_element_visible(self.FIRST_NAME_INPUT)
    
    def is_last_name_input_displayed(self) -> bool:
        """Проверить отображение поля фамилии"""
        return self.is_element_visible(self.LAST_NAME_INPUT)
    
    def is_email_input_displayed(self) -> bool:
        """Проверить отображение поля email"""
        return self.is_element_visible(self.EMAIL_INPUT)
    
    def is_password_input_displayed(self) -> bool:
        """Проверить отображение поля пароля"""
        return self.is_element_visible(self.PASSWORD_INPUT)
    
    def is_submit_button_displayed(self) -> bool:
        """Проверить отображение кнопки отправки"""
        return self.is_element_visible(self.SUBMIT_BUTTON)