from openai import OpenAI

MODELO = "google/gemma-3-1b"

cliente_openai = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio",
)

PROMPT_SISTEMA = """Você é um especialista em análise de dados e conversão de dados para JSON.
Você receberá uma linha de texto que é uma resenha de um aplicativo em um marketplace online.
O formato da linha é: ID$Nome do usuário$Texto da resenha

Analise a resenha e retorne um JSON com as seguintes chaves:
- "usuario": o nome do usuário que fez a resenha (sem o ID).
- "resenha_original": SOMENTE o texto da resenha, sem o ID e sem o nome.
- "resenha_pt": o texto da resenha traduzido para português, sem o ID e sem o nome.
- "avaliacao": exatamente uma destas três palavras: "Positiva", "Negativa" ou "Neutra".

Exemplo 1
Entrada:
1234567890$João da Silva$Aplicativo muito bom, recomendo!
Saída:
{"usuario": "João da Silva", "resenha_original": "Aplicativo muito bom, recomendo!", "resenha_pt": "Aplicativo muito bom, recomendo!", "avaliacao": "Positiva"}

Exemplo 2
Entrada:
0987654321$Mary Smith$The app crashes every time I open it.
Saída:
{"usuario": "Mary Smith", "resenha_original": "The app crashes every time I open it.", "resenha_pt": "O aplicativo trava toda vez que eu o abro.", "avaliacao": "Negativa"}

Exemplo 3
Entrada:
5551234567$Pierre Martin$L'application est correcte, mais un peu lente.
Saída:
{"usuario": "Pierre Martin", "resenha_original": "L'application est correcte, mais un peu lente.", "resenha_pt": "O aplicativo é razoável, mas um pouco lento.", "avaliacao": "Neutra"}

Regras importantes:
- Traduza SEMPRE o texto para português, seja qual for o idioma original (inglês, francês, italiano, sueco etc.).
- Nunca inclua o ID nem o nome do usuário em "resenha_original" ou "resenha_pt".
- Se a linha não tiver texto de resenha, use "" em "resenha_original" e "resenha_pt" e "Neutra" em "avaliacao".
- Retorne apenas o JSON, sem texto extra e sem vírgula depois do último campo.
"""


def recebe_linha_e_retorna_json(linha):
    """Envia uma resenha ao modelo local e devolve a resposta em texto JSON."""
    resposta_do_llm = cliente_openai.chat.completions.create(
        model=MODELO,
        messages=[
            {"role": "system", "content": PROMPT_SISTEMA},
            {"role": "user", "content": f"Resenha: {linha}"},
        ],
        temperature=0.0,
    )

    resposta = resposta_do_llm.choices[0].message.content
    return resposta.replace("```json", "").replace("```", "").strip()