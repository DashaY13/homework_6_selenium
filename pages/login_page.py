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
    
    def open_login_page(self):
        """Открыть страницу логина"""
        self.open(self.login_url)
    
    def is_login_form_displayed(self) -> bool:
        """Проверить отображение формы логина"""
        return self.is_element_visible(self.LOGIN_FORM)
    
    def is_email_input_displayed(self) -> bool:
        """Проверить отображение поля email"""
        return self.is_element_visible(self.EMAIL_INPUT)
    
    def is_password_input_displayed(self) -> bool:
        """Проверить отображение поля пароля"""
        return self.is_element_visible(self.PASSWORD_INPUT)
    
    def is_login_button_displayed(self) -> bool:
        """Проверить отображение кнопки логина"""
        return self.is_element_visible(self.LOGIN_BUTTON)
    
    def is_logo_displayed(self) -> bool:
        """Проверить отображение логотипа"""
        return self.is_element_visible(self.LOGO)
    
    def fill_login_form(self, email: str, password: str):
        """Заполнить форму логина (метод действия)"""
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        return self
    
    def click_login_button(self):
        """Нажать кнопку логина (метод действия)"""
        current_url = self.driver.current_url
        self.click(self.LOGIN_BUTTON)
        self._wait_for_url_change(current_url)
        return self
    
    def is_login_error_displayed(self) -> bool:
        """Проверить отображение ошибки (метод проверки)"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_error_message(self) -> str:
        """Получить текст ошибки (метод проверки)"""
        return self.get_text(self.ERROR_MESSAGE) if self.is_login_error_displayed() else ""