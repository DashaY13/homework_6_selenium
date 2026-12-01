import pytest
from pages.main_page import MainPage
from pages.catalog_page import CatalogPage
from pages.product_page import ProductPage
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage


class TestPageElements:
    """Проверка наличия элементов на страницах"""
    
    def test_main_page_has_all_elements(self, driver, base_url):
        page = MainPage(driver, base_url)
        page.open_main_page()
        
        assert page.is_element_visible(page.LOGO)
        assert page.is_element_visible(page.SEARCH_INPUT)
        assert page.is_element_visible(page.CART_ICON)
        assert page.is_element_visible(page.POPULAR_PRODUCTS)
        assert page.is_element_visible(page.PRODUCT_PRICES)
    
    def test_catalog_page_has_all_elements(self, driver, base_url):
        page = CatalogPage(driver, base_url)
        page.open_art_catalog()
        
        assert page.is_element_visible(page.CATEGORY_TITLE)
        assert page.is_element_visible(page.PRODUCT_LIST)
        assert page.is_element_visible(page.PAGINATION)
        assert page.is_element_visible(page.SORT_DROPDOWN)
        assert page.is_element_visible(page.BREADCRUMB)
    
    def test_product_page_has_all_elements(self, driver, base_url):
        page = ProductPage(driver, base_url)
        page.open_product(1)
        
        assert page.is_element_visible(page.PRODUCT_NAME)
        assert page.is_element_visible(page.PRODUCT_PRICE)
        assert page.is_element_visible(page.ADD_TO_CART_BUTTON)
        assert page.is_element_visible(page.PRODUCT_IMAGES)
        assert page.is_element_visible(page.PRODUCT_DESCRIPTION)
    
    def test_login_page_has_all_elements(self, driver, base_url):
        page = LoginPage(driver, base_url)
        page.open_login_page()
        
        assert page.is_element_visible(page.LOGIN_FORM)
        assert page.is_element_visible(page.EMAIL_INPUT)
        assert page.is_element_visible(page.PASSWORD_INPUT)
        assert page.is_element_visible(page.LOGIN_BUTTON)
        assert page.is_element_visible(page.LOGO)
    
    def test_registration_page_has_all_elements(self, driver, base_url):
        page = RegistrationPage(driver, base_url)
        page.open_registration_page()
        
        assert page.is_element_visible(page.FIRST_NAME_INPUT)
        assert page.is_element_visible(page.LAST_NAME_INPUT)
        assert page.is_element_visible(page.EMAIL_INPUT)
        assert page.is_element_visible(page.PASSWORD_INPUT)
        assert page.is_element_visible(page.SUBMIT_BUTTON)