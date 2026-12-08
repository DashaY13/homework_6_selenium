import pytest
import allure
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions


# Настройка корневого логгера
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("tests.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     choices=["chrome", "firefox", "edge"])
    parser.addoption("--base_url", action="store", default="http://localhost")


@pytest.fixture
def base_url(request):
    return request.config.getoption("--base_url")


@pytest.fixture
def browser_name(request):
    return request.config.getoption("--browser")


@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser")
    test_name = request.node.name
    
    logger.info(f"Запуск теста: {test_name}")
    logger.info(f"Браузер: {browser_name}")
    
    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )
    elif browser_name == "firefox":
        options = FirefoxOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options
        )
    elif browser_name == "edge":
        options = EdgeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install()),
            options=options
        )
    else:
        raise ValueError(f"Браузер '{browser_name}' не поддерживается")
    
    logger.info(f"Браузер {browser_name} запущен")
    
    yield driver
    
    logger.info(f"Тест {test_name} завершен. Закрытие браузера.")
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Снятие скриншота и добавление в Allure отчет при падении теста
    """
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            try:
                # Снимаем скриншот
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"Скриншот при падении: {item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
                
                # Добавляем HTML страницы
                allure.attach(
                    driver.page_source,
                    name=f"HTML страницы при падении: {item.name}",
                    attachment_type=allure.attachment_type.HTML
                )
                
                # Добавляем URL страницы
                allure.attach(
                    driver.current_url,
                    name="URL страницы при падении",
                    attachment_type=allure.attachment_type.TEXT
                )
                
                logger.error(f"Тест упал: {item.name}. Скриншот добавлен в отчет.")
                
            except Exception as e:
                logger.error(f"Не удалось сделать скриншот: {e}")