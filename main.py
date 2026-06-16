from supabase import create_client
import requests

SUPABASE_URL = "..."
SUPABASE_KEY = "..."

INSTANCE_ID = "..."
TOKEN = "..."

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

contatos = supabase.table("contatos").select("*").execute()

url = f"https://api.z-api.io/instances/{INSTANCE_ID}/token/{TOKEN}/send-text"

for contato in contatos.data:
    try:
        mensagem = f"Olá, {contato['nome']} tudo bem com você?"

        payload = {
            "phone": contato["telefone"],
            "message": mensagem
        }

        resposta = requests.post(url, json=payload)

        if resposta.status_code == 200:
            print(f"Enviado para {contato['nome']}")
        
        else:
            print(
                f"Erro para {contato['nome']} "
                f"({resposta.status_code})"
            )

    except Exception as erro:
        print(f"Falha ao processar {contato['nome']}: {erro}")
