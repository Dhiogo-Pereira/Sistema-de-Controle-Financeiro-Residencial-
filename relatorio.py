# Arq responsável por gerar o relatório em pdf

from fpdf import FPDF


def gerar_pdf(categorias, sessao):
    """Gera um relatório em PDF com os gastos da sessão atual."""
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, f"Relatório - {sessao}", ln=True)

    pdf.set_font("Arial", size=12)

    for categoria in categorias.values(): # Iteração nos objetos da classe cateogira
        if not categoria.despesas: # Verifica se a lista está vazia
            continue

        pdf.ln(5)
        pdf.cell(0, 10, f"Categoria: {categoria.nome}", ln=True)

        for d in categoria.despesas:
            pdf.cell(0, 8, f"{d.data} - R$ {d.valor:.2f} - {d.descricao}", ln=True)

        total = categoria.total_gasto()
        pdf.cell(0, 8, f"Total: R$ {total:.2f}", ln=True)

        if categoria.limite is not None and total > categoria.limite:
            pdf.set_text_color(255, 0, 0)
            pdf.cell(0, 8, f"[ALERTA] Limite ultrapassado! Limite: R$ {categoria.limite:.2f}", ln=True)
            pdf.set_text_color(0, 0, 0)

    nome = f"relatorio_{sessao}.pdf"
    pdf.output(nome)
