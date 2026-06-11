import logging
import openpyxl
from pathlib import Path

logger = logging.getLogger(__name__)


def generate_report(results, output_path):
    

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Resultados"

    
    ws.append(["payee_name", "amount", "status", "mensagem", "data_processamento"])

   
    for result in results:
        ws.append([
            result["payee_name"],
            result["amount"],
            result["status"],
            result["mensagem"],
            result["data_processamento"],
        ])

    wb.save(output_path)
    logger.info(f"Relatório gerado: {output_path} ({len(results)} registro(s)).")