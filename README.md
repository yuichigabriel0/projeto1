# projeto1
python+zapi+supabase

# Integração Supabase + Z-API

## Descrição

Este projeto realiza a leitura de contatos armazenados em uma tabela do Supabase e envia mensagens personalizadas para cada contato utilizando a Z-API.

Formato da mensagem enviada:

```text
Olá, <nome_contato> tudo bem com você?
```

---

## Requisitos

* Python 3.11 ou superior
* Conta no Supabase
* Conta na Z-API
* Instância da Z-API conectada ao WhatsApp

---

## Instalação

Instale as dependências:

```bash
pip install supabase requests
```

---

## Configuração do Supabase

### Criar projeto

1. Acesse o painel do Supabase.
2. Crie um novo projeto.
3. Copie:

   * Project URL
   * API Key (Publishable Key)

### Criar tabela

Nome da tabela:

```text
contatos
```

Estrutura:

| Campo    | Tipo |
| -------- | ---- |
| id       | int8 |
| nome     | text |
| telefone | text |

Exemplo de registro:

| id | nome    | telefone      |
| -- | ------- | ------------- |
| 1  | Gabriel | 5541999999999 |

---

## Configuração da Z-API

1. Criar uma instância.
2. Ler o QR Code com o WhatsApp.
3. Aguardar o status da instância ficar conectado.
4. Copiar:

   * Instance ID
   * Token

---

## Configuração do Script

Preencher os valores:

```python
SUPABASE_URL = "URL_DO_SUPABASE"
SUPABASE_KEY = "CHAVE_DO_SUPABASE"

INSTANCE_ID = "INSTANCE_ID"
TOKEN = "TOKEN"
```

---

## Execução

Executar:

```bash
python main.py
```

---

## Funcionamento

O sistema:

1. Consulta todos os registros da tabela `contatos`.
2. Percorre cada contato encontrado.
3. Monta a mensagem personalizada.
4. Envia a mensagem utilizando a Z-API.
5. Exibe no terminal o resultado do envio.

Exemplo:

```text
Enviado para Gabriel
Enviado para João
Enviado para Maria
```
