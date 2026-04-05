from datetime import datetime
from classes import Despesa, Categoria
from storage import salvar_dados, carregar_dados
from relatorio import gerar_pdf

# Categorias válidas do programinha
CATEGORIAS_VALIDAS = [
    "Educação", "Energia", "Água", "Internet",
    "Alimentação", "Transporte", "Residência", "Entretenimento"
]


def adicionar_despesa(categorias, valor, categoria_nome, descricao):
    """Cria e adiciona uma despesa à categoria correspondente."""
    if categoria_nome not in CATEGORIAS_VALIDAS:
        print("Categoria inválida!")
        return

    data = datetime.now().strftime("%d/%m/%Y")
    despesa = Despesa(valor, categoria_nome, data, descricao)

    cat = categorias[categoria_nome]
    cat.adicionar_despesa(despesa)

    # Alerta se o limite foi ultrapassado após adicionar
    if cat.verificar_limite():
        print(f"[ALERTA] Você ultrapassou o limite de {categoria_nome}! (Total: R$ {cat.total_gasto():.2f})")


def definir_limite(categorias, categoria_nome, limite):
    """Define o limite de gasto de uma categoria."""
    if categoria_nome in categorias:
        categorias[categoria_nome].limite = limite


def avancar_tempo(categorias, sessao):
    """
    Avança para o próximo mês, limpando as despesas da sessão atual.
    Retorna a nova sessao (str).
    """
    ano, mes = map(int, sessao.split("-"))

    mes += 1
    if mes > 12:
        mes = 1
        ano += 1

    nova_sessao = f"{ano}-{mes:02d}"

    for categoria in categorias.values():
        categoria.despesas.clear()

    print(f"Nova sessão iniciada: {nova_sessao}")
    return nova_sessao


def main():
    # Inicializa o dict com cada categoria instanciada
    categorias = {nome: Categoria(nome) for nome in CATEGORIAS_VALIDAS}
    sessao = datetime.now().strftime("%Y-%m")

    # Carrega os dados salvos, sessão pode ser sobrescrita pelo arquivo JSON
    sessao = carregar_dados(categorias, sessao) # Oq a função RETORNA para a variável é apenas a sessão atual

    while True:
        print("\n=== MENU ===")
        print("1 - Adicionar despesa")
        print("2 - Definir limite")
        print("3 - Gerar relatório PDF")
        print("4 - Avançar tempo (nova sessão)")
        print("5 - Sair")

        op = input("Escolha: ")

        if op == "1":
            print("Categorias disponíveis:")
            for c in CATEGORIAS_VALIDAS:
                print("-", c)
            categoria = input("Categoria: ")

            valor = float(input("Valor: "))
            descricao = input("Descrição: ")

            adicionar_despesa(categorias, valor, categoria, descricao)
            salvar_dados(categorias, sessao)

        elif op == "2":
            print("Categorias disponíveis:")
            for c in CATEGORIAS_VALIDAS:
                print("-", c)
            categoria = input("Categoria: ")

            limite = float(input("Limite: "))

            definir_limite(categorias, categoria, limite)
            salvar_dados(categorias, sessao)

        elif op == "3":
            gerar_pdf(categorias, sessao)

        elif op == "4":
            sessao = avancar_tempo(categorias, sessao)
            salvar_dados(categorias, sessao)

        elif op == "5":
            salvar_dados(categorias, sessao)
            print("Encerrando...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()
