# create_manual_pdf.py
import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors

def create_manual_pdf():
    """Cria um PDF com perguntas e respostas separadas por quebras de página"""

    os.makedirs("data", exist_ok=True)
    pdf_path = "data/The-Daily-Dish-FAQ.pdf"

    # FAQ estruturado - CADA PERGUNTA É UM BLOCO SEPARADO
    faq_list = [
        ("COMO FAZER UM PEDIDO?",
         "Para fazer um pedido, acesse nosso site www.thedailydish.com, escolha os produtos desejados, adicione ao carrinho e clique em Finalizar Compra."),

        ("QUAL O HORÁRIO DE FUNCIONAMENTO?",
         "Funcionamos de segunda a sexta-feira, das 8h às 22h, e aos sábados das 9h às 14h."),

        ("COMO CANCELAR UM PEDIDO?",
         "Para cancelar um pedido, entre em contato com nosso atendente pelo telefone (11) 9999-9999."),

        ("QUAIS SÃO AS FORMAS DE PAGAMENTO?",
         "Aceitamos cartões de crédito (Visa, Mastercard, American Express), cartão de débito, PIX e boleto bancário."),

        ("QUAL O PRAZO DE ENTREGA?",
         "O prazo de entrega é de 3 a 5 dias úteis para a região metropolitana e 5 a 7 dias para outras regiões."),

        ("O QUE É O DAILY DISH?",
         "O Daily Dish é um serviço de assinatura de refeições saudáveis e balanceadas, preparadas por chefs especializados."),

        ("COMO RASTREAR MEU PEDIDO?",
         "Você pode rastrear seu pedido através do nosso site, na seção Meus Pedidos."),

        ("POLÍTICA DE DEVOLUÇÃO?",
         "Aceitamos devoluções em até 7 dias após o recebimento do produto. O produto deve estar na embalagem original."),

        ("CONTATO PARA DÚVIDAS?",
         "Telefone: (11) 9999-9999, E-mail: contato@thedailydish.com, WhatsApp: (11) 98888-8888."),

        ("POSSO ALTERAR MEU PEDIDO?",
         "Sim, é possível alterar seu pedido desde que ele ainda não tenha sido processado."),

        ("OFERECEM DESCONTOS PARA ASSINATURAS?",
         "Sim! Oferecemos descontos progressivos: Plano mensal: 10%, Plano trimestral: 15%, Plano semestral: 20%, Plano anual: 25%."),

        ("QUAIS DIETAS VOCÊS ATENDEM?",
         "Atendemos diversas dietas: Vegetariana, Vegana, Sem glúten, Sem lactose, Low carb, Cetogênica, Paleolítica e Dieta mediterrânea."),
    ]

    print(f"📝 Criando PDF com {len(faq_list)} perguntas...")

    # Configurar o documento
    doc = SimpleDocTemplate(pdf_path, pagesize=letter)
    styles = getSampleStyleSheet()

    # Estilos
    style_title = ParagraphStyle(
        'Title',
        parent=styles['Title'],
        fontSize=18,
        leading=22,
        alignment=TA_CENTER,
        spaceAfter=12,
        textColor=colors.darkblue,
        fontName='Helvetica-Bold',
    )

    style_question = ParagraphStyle(
        'Question',
        parent=styles['Normal'],
        fontSize=13,
        leading=16,
        alignment=TA_LEFT,
        spaceAfter=8,
        textColor=colors.darkblue,
        fontName='Helvetica-Bold',
    )

    style_answer = ParagraphStyle(
        'Answer',
        parent=styles['Normal'],
        fontSize=11,
        leading=14,
        alignment=TA_JUSTIFY,
        spaceAfter=20,  # ← ESPAÇO MAIOR ENTRE PERGUNTAS
        textColor=colors.black,
    )

    # Construir o documento
    story = []

    # Título
    story.append(Paragraph("THE DAILY DISH", style_title))
    story.append(Paragraph("PERGUNTAS FREQUENTES (FAQ)", style_title))
    story.append(Spacer(1, 30))

    # Adicionar cada pergunta como um bloco separado
    for i, (pergunta, resposta) in enumerate(faq_list, 1):
        # Número da pergunta
        story.append(Paragraph(f"{i}. {pergunta}", style_question))
        story.append(Paragraph(resposta, style_answer))
        story.append(Spacer(1, 15))  # Espaço entre perguntas

    # Gerar o PDF
    doc.build(story)

    # Verificar
    if os.path.exists(pdf_path):
        tamanho = os.path.getsize(pdf_path)
        print(f"✅ PDF criado com sucesso!")
        print(f"   📁 Local: {pdf_path}")
        print(f"   📊 Tamanho: {tamanho} bytes")
        print(f"   📝 Perguntas: {len(faq_list)}")
        return True
    else:
        print("❌ Falha ao criar o PDF")
        return False

if __name__ == "__main__":
    create_manual_pdf()