# Controla os dados :D
# puxa e salva no JSONzito

import json
import os
from classes import Despesa

ARQUIVO = "dados.json"


def salvar_dados(categorias, sessao):
    """Salva os dados no arquivo JSON."""
    dados = {
        "sessao": sessao,
        "categorias": {}
    }

    # O for abaixo serve para colocar os dados no padrão JSON
    for nome, categoria in categorias.items():
        dados["categorias"][nome] = {
            "limite": categoria.limite,
            "despesas": [
                {
                    "valor": d.valor,
                    "data": d.data,
                    "descricao": d.descricao
                }
                for d in categoria.despesas
            ]
        }

    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


def carregar_dados(categorias, sessao):
    """
    Lê o arquivo JSON e popula o dict de categorias.
    Retorna a sessao carregada (ou a atual se o arquivo não existir),
    pois strings são imutáveis e não podem ser alteradas por referência.
    """
    if not os.path.exists(ARQUIVO):
        return sessao # Nenhum dado salvo, mantém a sessao atual

    with open(ARQUIVO, "r", encoding="utf-8") as f:
        dados = json.load(f)

    # Sobrescreve a sessão com o valor do arquivo, se existir
    sessao = dados.get("sessao", sessao)

    for nome, info in dados.get("categorias", {}).items():
        if nome in categorias:
            categorias[nome].limite = info["limite"]

            for d in info["despesas"]:
                despesa = Despesa(d["valor"], nome, d["data"], d["descricao"])
                categorias[nome].adicionar_despesa(despesa)

    return sessao
