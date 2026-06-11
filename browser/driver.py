import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

logger = logging.getLogger(__name__)


def init_driver(headless: bool = False) -> webdriver.Chrome:

    logger.info("Inicializando o Chrome WebDriver...")

    options = _build_options(headless)
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(10)

    logger.info("WebDriver inicializado com sucesso.")
    return driver


def _build_options(headless: bool) -> Options:
    
    options = Options()

    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument('--start-maximized')
    options.add_argument('--disable-notifications')
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(
        "--disable-features=PasswordLeakDetection,PasswordManager,AutofillServerCommunication"
    )

    prefs = {
        
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_settings.popups": 0,
        "profile.default_content_setting_values.notifications": 2,
        "safebrowsing.enabled": False,
        "autofill.profile_enabled": False,         
        "credentials_enable_service": False      
    }
    

    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_experimental_option("prefs", prefs)

    return options