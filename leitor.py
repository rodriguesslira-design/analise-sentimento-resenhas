import json

from contato_llm import recebe_linha_e_retorna_json

ARQUIVO_RESENHAS = "resenhas.txt"
SEPARADOR = "###"


def ler_resenhas(caminho):
    """Lê o arquivo e devolve uma lista de resenhas, ignorando linhas vazias."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return [linha.strip() for linha in arquivo if linha.strip()]


def analisar_resenhas(resenhas):
    """Envia cada resenha ao modelo e devolve as respostas convertidas em dicionários."""
    resultados = []
    for numero, resenha in enumerate(resenhas, start=1):
        resposta = recebe_linha_e_retorna_json(resenha)
        try:
            resultados.append(json.loads(resposta))
        except json.JSONDecodeError:
            print(f"Aviso: a resenha {numero} voltou em formato inválido e foi ignorada.")
    return resultados


def contar_avaliacoes(resultados):
    """Conta quantas resenhas são positivas, negativas, neutras ou fora do padrão."""
    contagem = {"Positiva": 0, "Negativa": 0, "Neutra": 0, "Fora do padrão": 0}
    for item in resultados:
        avaliacao = item.get("avaliacao", "").strip().capitalize()
        chave = avaliacao if avaliacao in contagem else "Fora do padrão"
        contagem[chave] += 1
    return contagem


def juntar_textos(resultados):
    """Junta as resenhas traduzidas para o português em um único texto."""
    return SEPARADOR.join(item.get("resenha_pt", "") for item in resultados)


def main():
    resenhas = ler_resenhas(ARQUIVO_RESENHAS)
    resultados = analisar_resenhas(resenhas)
    contagem = contar_avaliacoes(resultados)

    print(f"Resenhas analisadas: {len(resultados)} de {len(resenhas)}\n")
    for avaliacao, total in contagem.items():
        if total or avaliacao != "Fora do padrão":
            print(f"{avaliacao}: {total}")
    print()
    print(juntar_textos(resultados))


if __name__ == "__main__":
    main()
