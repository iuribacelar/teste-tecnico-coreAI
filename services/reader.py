import pandas as pd
import logging

logger = logging.getLogger(__name__)

COLUNAS_ESPERADAS = [
    "payee_name",
    "address",
    "city",
    "state",
    "zip_code",
    "phone",
    "account",
    "verify_account",
    "amount",
]


def read_payments(file_path: str) -> list[dict]:

    logger.info(f"Lendo planilha de pagamentos: {file_path}")

    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path, dtype=str)
    else:
        df = pd.read_excel(file_path, dtype=str)

    df.columns = df.columns.str.strip().str.lower()

    _validate_columns(df, file_path)

    df = df.dropna(how="all")
    df = df.fillna("")

    payments = df.to_dict(orient="records")

    logger.info(f"{len(payments)} pagamento(s) carregado(s) com sucesso.")
    return payments


def _validate_columns(df: pd.DataFrame, file_path: str) -> None:
    
    colunas_ausentes = [col for col in COLUNAS_ESPERADAS if col not in df.columns]
    if colunas_ausentes:
        raise ValueError(
            f"Colunas obrigatórias ausentes em '{file_path}': {colunas_ausentes}\n"
            f"Colunas encontradas: {list(df.columns)}"
        )
