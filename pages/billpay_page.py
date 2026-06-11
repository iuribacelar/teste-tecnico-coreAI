import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)

BILLPAY_URL = "https://parabank.parasoft.com/parabank/billpay.htm"


class BillPayPage:
    

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def navigate(self):
        
        self.driver.get(BILLPAY_URL)
        self.wait.until(EC.presence_of_element_located((By.NAME, "payee.name")))
        logger.info("Formulário de Bill Pay carregado.")

    def _fill(self, by, selector, value):
        
        element = self.wait.until(EC.element_to_be_clickable((by, selector)))
        element.clear()
        element.send_keys(str(value))

    def fill_form(self, payment):
        
        self._fill(By.NAME, "payee.name",             payment["payee_name"])
        self._fill(By.NAME, "payee.address.street",   payment["address"])
        self._fill(By.NAME, "payee.address.city",     payment["city"])
        self._fill(By.NAME, "payee.address.state",    payment["state"])
        self._fill(By.NAME, "payee.address.zipCode",  payment["zip_code"])
        self._fill(By.NAME, "payee.phoneNumber",      payment["phone"])
        self._fill(By.NAME, "payee.accountNumber",    payment["account"])
        self._fill(By.NAME, "verifyAccount",          payment["verify_account"])
        self._fill(By.NAME, "amount",                 payment["amount"])

        
        select_element = self.driver.find_element(By.NAME, "fromAccountId")
        Select(select_element).select_by_index(0)

    def submit(self):
        
        button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@value='Send Payment']"))
        )
        button.click()

    def get_result(self):
   
        try:
            
            self.wait.until(
                EC.text_to_be_present_in_element(
                    (By.XPATH, "//div[@id='billpayResult']//h1[@class='title']"),
                    "Bill Payment"
                )
            )
            result_div = self.driver.find_element(By.ID, "billpayResult")
            title      = result_div.find_element(By.CLASS_NAME, "title").text.strip()
            paragraphs = result_div.find_elements(By.TAG_NAME, "p")
            message    = paragraphs[0].text.strip() if paragraphs else ""

            return {"status": "SUCESSO", "mensagem": f"{title} | {message}"}

        except Exception:
            
            error_elements = self.driver.find_elements(By.XPATH, "//span[contains(@class,'error')]")
            errors = [e.text.strip() for e in error_elements if e.text.strip()]
            mensagem = " | ".join(errors) if errors else "Erro desconhecido retornado pelo portal."

            return {"status": "ERRO", "mensagem": mensagem}

    def process_payment(self, payment):
        """Executa o fluxo completo: navega, preenche, envia e retorna o resultado."""
        logger.info(f"Processando pagamento: {payment.get('payee_name')}")
        self.navigate()
        self.fill_form(payment)
        self.submit()
        return self.get_result()