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
        
        assert page.is_logo_displayed(), "Логотип не отображается"
        assert page.is_search_input_displayed(), "Поле поиска не отображается"
        assert page.is_cart_icon_displayed(), "Иконка корзины не отображается"
        assert page.is_popular_products_displayed(), "Блок популярных товаров не отображается"
        assert len(page.get_all_prices()) > 0, "Цены товаров не отображаются"
    
    def test_catalog_page_has_all_elements(self, driver, base_url):
        page = CatalogPage(driver, base_url)
        page.open_art_catalog()
        
        assert page.is_category_title_displayed(), "Заголовок категории не отображается"
        assert page.is_product_list_displayed(), "Список товаров не отображается"
        assert page.is_pagination_displayed(), "Пагинация не отображается"
        assert page.is_sort_dropdown_displayed(), "Сортировка не отображается"
        assert page.is_breadcrumb_displayed(), "Хлебные крошки не отображаются"
    
    def test_product_page_has_all_elements(self, driver, base_url):
        page = ProductPage(driver, base_url)
        page.open_product_by_id(1)
        
        assert page.get_product_name(), "Название товара не отображается"
        assert page.get_product_price(), "Цена товара не отображается"
        assert page.is_product_description_displayed(), "Описание не отображается"
        assert page.is_add_to_cart_button_displayed(), "Кнопка 'В корзину' не отображается"
    
    def test_login_page_has_all_elements(self, driver, base_url):
        page = LoginPage(driver, base_url)
        page.open_login_page()
        
        assert page.is_login_form_displayed(), "Форма логина не отображается"
        assert page.is_email_input_displayed(), "Поле email не отображается"
        assert page.is_password_input_displayed(), "Поле пароля не отображается"
        assert page.is_login_button_displayed(), "Кнопка логина не отображается"
        assert page.is_logo_displayed(), "Логотип не отображается"
    
    def test_registration_page_has_all_elements(self, driver, base_url):
        page = RegistrationPage(driver, base_url)
        page.open_registration_page()
        
        assert page.is_first_name_input_displayed(), "Поле имени не отображается"
        assert page.is_last_name_input_displayed(), "Поле фамилии не отображается"
        assert page.is_email_input_displayed(), "Поле email не отображается"
        assert page.is_password_input_displayed(), "Поле пароля не отображается"
        assert page.is_submit_button_displayed(), "Кнопка отправки не отображается"