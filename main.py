import logging
import uuid
from datetime import datetime
from pathlib import Path
from browser.driver import init_driver
from pages.register_page import RegisterPage
from pages.billpay_page import BillPayPage
from services.reader import read_payments
from services.reporter import generate_report
from config import URL_BASE_PARABANK

# Bloco de código que configura o logging
Path("logs").mkdir(exist_ok=True)
log_filename = f"logs/execucao_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(log_filename, encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)


def main():
    driver = init_driver(headless=False)
    results = []

    ### Etapa 1: Acessar o portal ParaBank
    driver.get(URL_BASE_PARABANK)
    logger.info("Portal ParaBank acessado.")

    ### Etapa 2: Criar novo usuário
    novo_usuario = {
        "first_name": "RPA",
        "last_name":  "CoreAI",
        "address":    "123 Main St",
        "city":       "Springfield",
        "state":      "IL",
        "zip_code":   "62704",
        "phone":      "2175550000",
        "ssn":        "123-45-6789",
        "username":   f"rpa_user_{uuid.uuid4().hex[:6]}",
        "password":   "Senha@123",
    }

    register_page = RegisterPage(driver)
    register_page.navigate_to_register_page()
    register_page.register_user(novo_usuario)
    logger.info(f"Usuário criado: {novo_usuario['username']}")

    ### Etapa 3: Realizar login

    driver.get(URL_BASE_PARABANK)##observação: ao registrar um novo usuário, a conta já é autenticada, não sendo necessário logar com usuário e senha.
    logger.info("Login realizado com sucesso.")

    ### Etapa 4 e 5: Acessar Bill Pay e ler a planilha de pagamentos
    payments = read_payments("data/pagamentos_parabank_teste_rpa.xlsx")
    logger.info(f"{len(payments)} pagamento(s) encontrado(s).")

    ### Etapas 6, 7 e 8: Processar cada pagamento e registrar o resultado
    billpay = BillPayPage(driver)

    for index, payment in enumerate(payments, start=1):
        logger.info(f"[{index}/{len(payments)}] Processando: {payment['payee_name']}")

        try:
            retorno = billpay.process_payment(payment)
            status   = retorno["status"]
            mensagem = retorno["mensagem"]
        except Exception as e:
            status   = "ERRO"
            mensagem = str(e)

        logger.info(f"  Status  : {status}")
        logger.info(f"  Mensagem: {mensagem}")

        results.append({
            "payee_name":         payment["payee_name"],
            "amount":             payment["amount"],
            "status":             status,
            "mensagem":           mensagem,
            "data_processamento": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        })

    ### Etapa 9: Gerar arquivo final com o resultado
    Path("output").mkdir(exist_ok=True)
    output_file = f"output/resultado_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    generate_report(results, output_file)

    driver.quit()
    logger.info("Automação finalizada.")


if __name__ == "__main__":
    main()