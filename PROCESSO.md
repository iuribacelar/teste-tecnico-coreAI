# Documentação do Processo Automatizado

## Visão Geral

Esta automação realiza o pagamento de contas no portal ParaBank a partir de uma planilha de entrada, registrando o resultado de cada operação em um arquivo de saída.

---

## Passo a Passo do Processo

### 1. Acesso ao portal
A automação abre o navegador e acessa o portal ParaBank:
`https://parabank.parasoft.com/parabank/`

---

### 2. Criação de usuário e autenticação
Um novo usuário é criado automaticamente pela automação com um username único gerado a cada execução (ex: `rpa_user_a3f9c1`).

O formulário de registro é preenchido com os seguintes dados:
- Nome, sobrenome, endereço, cidade, estado e CEP
- Telefone e CPF (SSN)
- Username e senha

> **Observação:** o portal ParaBank autentica o usuário automaticamente ao concluir o registro. Por esse motivo, uma etapa de login separada não é necessária — a sessão já está ativa e a automação segue diretamente para o Bill Pay.

---

### 3. Leitura da planilha
A automação lê o arquivo `data/pagamentos_parabank_teste_rpa.xlsx` e carrega todos os pagamentos a serem processados.

Campos esperados na planilha:
| Campo | Descrição |
|---|---|
| payee_name | Nome do beneficiário |
| address | Endereço |
| city | Cidade |
| state | Estado |
| zip_code | CEP |
| phone | Telefone |
| account | Número da conta |
| verify_account | Confirmação da conta |
| amount | Valor do pagamento |

---

### 4. Processamento dos pagamentos
Para cada linha da planilha, a automação:

1. Acessa a funcionalidade **Bill Pay** no portal
2. Preenche os dados do beneficiário (nome, endereço, telefone)
3. Preenche os dados bancários (conta, confirmação e valor)
4. Seleciona a conta de origem disponível
5. Clica em **Send Payment**
6. Captura a mensagem de retorno exibida pelo portal

> A última linha da planilha possui `account` diferente de `verify_account` propositalmente, para validar se a automação captura corretamente o erro retornado pelo portal.

---

### 5. Geração do relatório
Ao final do processamento, é gerado automaticamente um arquivo Excel em:
`output/resultado_YYYYMMDD_HHMMSS.xlsx`

Campos do relatório:
| Campo | Descrição |
|---|---|
| payee_name | Nome do beneficiário |
| amount | Valor do pagamento |
| status | SUCESSO ou ERRO |
| mensagem | Mensagem retornada pelo portal |
| data_processamento | Data e hora do processamento |

---

### 6. Log de execução
Durante toda a execução, as ações e resultados são registrados em:
`logs/execucao_YYYYMMDD_HHMMSS.log`

O log serve como evidência da execução e registra cada etapa, incluindo erros encontrados.

---

## Fluxo Resumido

```
Abrir portal → Criar usuário → Sessão autenticada automaticamente
    → Ler planilha → Para cada pagamento: preencher formulário → enviar → capturar resultado
        → Gerar relatório → Encerrar
```