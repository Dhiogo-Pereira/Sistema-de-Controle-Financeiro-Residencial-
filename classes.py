# Classes do programinha

from datetime import datetime

class Despesa:
    """
    Representa uma despesa individual.
    """
    
    def __init__(self, valor, categoria, data, descricao):
        self.valor = float(valor)
        self.categoria = categoria
        self.data = data
        self.descricao = descricao


class Categoria:
    """
    Representa uma categoria de gastos (ex: Alimentação).
    Armazena despesas e controla limites.
    """
    
    def __init__(self, nome, limite=None):
        self.nome = nome
        self.limite = limite # Limite opcional
        self.despesas = [] # Lista de despesas da categoria especificada na variável "nome"
        # Cada objeto (categoria), possui uma lista que contêm os objetos das despesas

    def adicionar_despesa(self, despesa):
        self.despesas.append(despesa) # Composição, despesa está contida na lista da classe categoria

    def total_gasto(self):
        return sum(d.valor for d in self.despesas) # Calcula o total gasto da categoria

    def verificar_limite(self):
        """Verifica se ultrapassou o limite, retorna True ou False."""
        if self.limite is None:
            return False
        return self.total_gasto() > self.limite
