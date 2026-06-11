# Automação RPA — ParaBank Bill Pay
**Teste Técnico | Core AI Consultoria**

Automação desenvolvida em Python para processar pagamentos no portal demo ParaBank, lendo os dados de uma planilha de entrada e gerando um relatório com o resultado de cada operação.

---

## Pré-requisitos

Antes de executar o projeto, certifique-se de ter instalado:

- [Python 3.10+](https://www.python.org/downloads/)
- [Google Chrome](https://www.google.com/chrome/) atualizado

> O ChromeDriver é gerenciado automaticamente pelo projeto — não é necessário instalar manualmente.

---

## Instalação

**1. Obtenha o projeto**

Via Git:
```bash
git clone https://github.com/iuribacelar/teste-tecnico-coreAI.git
cd teste-tecnico-coreai
```

Ou baixe o ZIP diretamente pelo GitHub em **Code > Download ZIP** e extraia a pasta.

**2. Crie e ative o ambiente virtual**

Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

Mac/Linux:
```bash
python -m venv venv
source venv/bin/activate
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

---

## Execução

Com o ambiente virtual ativo, execute na raiz do projeto:

```bash
python main.py
```

O browser será aberto automaticamente e a automação será executada.

---

## Estrutura do projeto

```
teste-tecnico-coreai/
├── browser/
│   └── driver.py           # Configuração do Selenium WebDriver
├── data/
│   └── pagamentos_parabank_teste_rpa.xlsx  # Planilha de entrada
├── docs/
│   └── processo.md         # Documentação do processo automatizado
├── logs/                   # Logs gerados a cada execução
├── output/                 # Relatório gerado a cada execução
├── pages/
│   ├── billpay_page.py     # Page Object da tela de Bill Pay
│   └── register_page.py    # Page Object da tela de Registro
├── services/
│   ├── reader.py           # Leitura da planilha de entrada
│   └── reporter.py         # Geração do relatório de saída
├── config.py               # Configurações gerais do projeto
├── main.py                 # Ponto de entrada da automação
└── requirements.txt        # Dependências do projeto
```

---

## Arquivos gerados

Após a execução, dois arquivos são gerados automaticamente:

- **`output/resultado_YYYYMMDD_HHMMSS.xlsx`** — relatório com o status de cada pagamento processado
- **`logs/execucao_YYYYMMDD_HHMMSS.log`** — log completo da execução

