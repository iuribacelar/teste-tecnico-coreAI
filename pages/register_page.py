import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import URL_BASE_PARABANK

logger = logging.getLogger(__name__)


class RegisterPage:
   

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        
        self._REGISTER_LINK          = URL_BASE_PARABANK + "register.htm"
        self._FIRST_NAME_INPUT       = (By.ID, "customer.firstName")
        self._LAST_NAME_INPUT        = (By.ID, "customer.lastName")
        self._ADDRESS_INPUT          = (By.ID, "customer.address.street")
        self._CITY_INPUT             = (By.ID, "customer.address.city")
        self._STATE_INPUT            = (By.ID, "customer.address.state")
        self._ZIP_CODE_INPUT         = (By.ID, "customer.address.zipCode")
        self._PHONE_INPUT            = (By.ID, "customer.phoneNumber")
        self._SSN_INPUT              = (By.ID, "customer.ssn")
        self._USERNAME_INPUT         = (By.ID, "customer.username")
        self._PASSWORD_INPUT         = (By.ID, "customer.password")
        self._CONFIRM_PASSWORD_INPUT = (By.ID, "repeatedPassword")
        self._REGISTER_BUTTON        = (By.XPATH, "//input[@type='submit'][@value='Register']")
        self._SUCCESS_MESSAGE        = (By.XPATH, "//p[contains(text(), 'Your account was created successfully.')]")

    def _fill_field(self, locator, value):
        
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(str(value))

    def navigate_to_register_page(self):
        
        logger.info("Navegando para a página de registro.")
        self.driver.get(self._REGISTER_LINK)

    def register_user(self, user_data: dict):
        
        logger.info(f"Registrando usuário: {user_data['username']}")

        self._fill_field(self._FIRST_NAME_INPUT,       user_data["first_name"])
        self._fill_field(self._LAST_NAME_INPUT,        user_data["last_name"])
        self._fill_field(self._ADDRESS_INPUT,          user_data["address"])
        self._fill_field(self._CITY_INPUT,             user_data["city"])
        self._fill_field(self._STATE_INPUT,            user_data["state"])
        self._fill_field(self._ZIP_CODE_INPUT,         user_data["zip_code"])
        self._fill_field(self._PHONE_INPUT,            user_data["phone"])
        self._fill_field(self._SSN_INPUT,              user_data["ssn"])
        self._fill_field(self._USERNAME_INPUT,         user_data["username"])
        self._fill_field(self._PASSWORD_INPUT,         user_data["password"])
        self._fill_field(self._CONFIRM_PASSWORD_INPUT, user_data["password"])

        register_btn = self.wait.until(EC.element_to_be_clickable(self._REGISTER_BUTTON))
        register_btn.click()

        self.wait.until(EC.visibility_of_element_located(self._SUCCESS_MESSAGE))
        logger.info("Usuário registrado com sucesso.")