# Análise de sentimento de resenhas com LLM local

O programa lê resenhas de um aplicativo, envia cada uma a um modelo de linguagem rodando localmente no **LM Studio** e recebe de volta um JSON com:

- `avaliacao`: classificação da resenha (Positiva, Negativa ou Neutra);
- `resenha_pt`: a resenha traduzida para o português.

No final, o script mostra quantas resenhas caíram em cada categoria e junta todos os textos em português em um único bloco, separados por `###`.

## Estrutura do projeto

```
├── leitor.py          # programa principal
├── contato_llm.py     # prompt e chamada ao modelo local
├── resenhas.txt       # dados de entrada
├── requirements.txt   # dependências
└── README.md
```

## Como funciona

1. `leitor.py` lê o arquivo `resenhas.txt`. Cada linha segue o formato `ID$Nome$Texto da resenha`. Linhas vazias e linhas sem texto de resenha são descartadas.
2. Para cada linha, chama `recebe_linha_e_retorna_json` (em `contato_llm.py`), que consulta o modelo local.
3. A resposta é convertida de JSON para dicionário. Respostas em formato inválido são avisadas e ignoradas.
4. O script conta as avaliações e imprime o resumo.

## Requisitos

- Python 3.10 ou superior
- [LM Studio](https://lmstudio.ai/) com um modelo carregado (por exemplo, `google/gemma-3-1b`) e o servidor local ligado

## Como rodar

```bash
python -m pip install -r requirements.txt
python leitor.py
```

## Exemplo de saída

Teste com o modelo `google/gemma-3-1b`:

```
Resenhas analisadas: 24 de 24

Positiva: 9
Negativa: 13
Neutra: 2
```

## Limitações

- Com o modelo `gemma-3-1b`, algumas resenhas em francês e italiano não foram traduzidas. Modelos maiores ainda não foram testados.
- Modelos pequenos podem classificar errado ou devolver JSON inválido. O script avisa quando o formato vem inválido, mas não corrige.

## Autor

Luan Lira, [LinkedIn](https://www.linkedin.com/in/luan-rodriguees)