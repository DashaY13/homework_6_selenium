from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Страница логина (админка и пользовательская)"""
    
    PAGE_LOADING_INDICATOR = (By.CSS_SELECTOR, "form#login_form")
    
    EMAIL_INPUT = (By.CSS_SELECTOR, "input#email")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input#passwd")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button#submit_login")
    LOGIN_FORM = (By.CSS_SELECTOR, "form#login_form")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "div.alert-danger")
    FORGOT_PASSWORD_LINK = (By.CSS_SELECTOR, "a[href*='password']")
    LOGO = (By.CSS_SELECTOR, "img[alt='PrestaShop']")
    LANGUAGE_SELECTOR = (By.CSS_SELECTOR, "select#language")
    
    def __init__(self, driver, base_url, login_url="/administration"):
        super().__init__(driver, base_url)
        self.login_url = login_url
    
    def open_login_page(self):
        """Открыть страницу логина"""
        self.open(self.login_url)
    
    def login(self, email: str, password: str):
        """
        Выполнить логин
        :return: True если успешно, False если ошибка
        """
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        
        # Ждем результат (переадресацию или ошибку)
        self.wait_for_login_result()
        
        return not self.is_login_error_displayed()
    
    def wait_for_login_result(self):
        """Дождаться результата логина"""
        self.wait.until(
            lambda driver: (
                driver.current_url != f"{self.base_url}{self.login_url}" or
                self.is_element_present(self.ERROR_MESSAGE)
            )
        )
    
    def is_login_error_displayed(self) -> bool:
        """Проверить, отображается ли ошибка логина"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_error_message(self) -> str:
        """Получить текст ошибки"""
        return self.get_text(self.ERROR_MESSAGE) if self.is_login_error_displayed() else ""