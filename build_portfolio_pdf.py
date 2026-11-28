"""
build_portfolio_pdf.py - Gerador do Documento Oficial em PDF para Portfólio e GitHub
Projeto de Extensão I - Bacharelado em Sistemas de Informação
Anhanguera / Cogna Educação
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber > 1:  # Pula a capa
            self.saveState()
            self.setFont("Helvetica", 8)
            self.setFillColor(colors.HexColor("#64748b"))
            
            # Cabeçalho Superior
            self.drawString(54, 802, "PROJETO DE EXTENSÃO I — SISTEMAS DE INFORMAÇÃO")
            self.drawRightString(540, 802, "PORTFÓLIO ACADÊMICO")
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.6)
            self.line(54, 796, 540, 796)
            
            # Rodapé Inferior
            self.line(54, 45, 540, 45)
            self.drawString(54, 32, "Faculdade Anhanguera | Bacharelado em Sistemas de Informação — Res. CNE/CES nº 7/2018")
            page_text = f"Página {self._pageNumber} de {page_count}"
            self.drawRightString(540, 32, page_text)
            self.restoreState()

def create_pdf(filename="Projeto_de_Extensao_I_Sistemas_de_Informacao_Portfolio_Final.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Cores do Projeto
    primary_color = colors.HexColor("#1e3a8a")     # Azul escuro institucional
    secondary_color = colors.HexColor("#0d9488")   # Teal
    accent_color = colors.HexColor("#2563eb")      # Azul vivo
    dark_neutral = colors.HexColor("#0f172a")      # Quase preto
    text_color = colors.HexColor("#334155")        # Grafite texto
    bg_light = colors.HexColor("#f8fafc")          # Fundo tabela suave
    border_color = colors.HexColor("#e2e8f0")

    # Estilos Customizados
    styles.add(ParagraphStyle(
        'CoverInstitution',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=primary_color,
        alignment=1, # Centralizado
        spaceAfter=6
    ))

    styles.add(ParagraphStyle(
        'CoverCourse',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=18,
        textColor=dark_neutral,
        alignment=1,
        spaceAfter=25
    ))

    styles.add(ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=26,
        textColor=primary_color,
        alignment=1,
        spaceAfter=12
    ))

    styles.add(ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=17,
        textColor=text_color,
        alignment=1,
        spaceAfter=35
    ))

    styles.add(ParagraphStyle(
        'CoverAuthor',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=16,
        textColor=dark_neutral,
        alignment=1,
        spaceAfter=4
    ))

    styles.add(ParagraphStyle(
        'CoverDetails',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#64748b"),
        alignment=1
    ))

    styles.add(ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=primary_color,
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    ))

    styles.add(ParagraphStyle(
        'SubSectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=secondary_color,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    ))

    styles.add(ParagraphStyle(
        'BodyCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.2,
        leading=13.8,
        textColor=text_color,
        alignment=4, # Justificado
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        'BodyHighlight',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9.5,
        leading=14.5,
        textColor=colors.HexColor("#1e293b"),
        alignment=4,
        spaceAfter=6
    ))

    styles.add(ParagraphStyle(
        'QuoteText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=14,
        textColor=colors.HexColor("#334155"),
        spaceBefore=4,
        spaceAfter=6
    ))

    styles.add(ParagraphStyle(
        'TableContent',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=text_color
    ))

    styles.add(ParagraphStyle(
        'TableContentBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=12,
        textColor=dark_neutral
    ))

    styles.add(ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=13,
        textColor=colors.white,
        alignment=1
    ))

    story = []

    # =========================================================================
    # CAPA DO PORTFÓLIO
    # =========================================================================
    story.append(Spacer(1, 40))
    story.append(Paragraph("FACULDADE ANHANGUERA — GRUPO COGNA EDUCAÇÃO", styles['CoverInstitution']))
    story.append(Paragraph("BACHARELADO EM SISTEMAS DE INFORMAÇÃO", styles['CoverCourse']))
    story.append(HRFlowable(width="60%", thickness=2, color=primary_color, spaceBefore=0, spaceAfter=45))

    story.append(Paragraph("RELATÓRIO FINAL DE EXTENSÃO UNIVERSITÁRIA", styles['SubSectionHeading']))
    story.append(Paragraph("INCLUSÃO DIGITAL E GESTÃO DA INFORMAÇÃO PARA O TERCEIRO SETOR", styles['CoverTitle']))
    story.append(Paragraph("Capacitação Tecnológica Comunitária e Desenvolvimento do Sistema Web de Gestão Comunitária (SGCom)", styles['CoverSubtitle']))

    story.append(Spacer(1, 45))

    # Box com Dados do Aluno na Capa
    aluno_box_data = [
        [Paragraph("<b>Discente Extensionista:</b>", styles['TableContentBold']), Paragraph("Bruno Cardoso De Oliveira Souza", styles['TableContent'])],
        [Paragraph("<b>Registro Acadêmico (RA):</b>", styles['TableContentBold']), Paragraph("8447403702", styles['TableContent'])],
        [Paragraph("<b>Componente Curricular:</b>", styles['TableContentBold']), Paragraph("Projeto de Extensão I — Sistemas de Informação", styles['TableContent'])],
        [Paragraph("<b>Programa Extensionista:</b>", styles['TableContentBold']), Paragraph("Programa de Contexto à Comunidade", styles['TableContent'])],
        [Paragraph("<b>Instituição Parceira:</b>", styles['TableContentBold']), Paragraph("Associação Beneficente Comunitária Esperança e Vida", styles['TableContent'])],
        [Paragraph("<b>Polo de Apoio:</b>", styles['TableContentBold']), Paragraph("Polo de Apoio Presencial Anhanguera — São Paulo/SP", styles['TableContent'])]
    ]
    aluno_table = Table(aluno_box_data, colWidths=[150, 310])
    aluno_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f1f5f9")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#cbd5e1")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor("#e2e8f0")),
    ]))
    story.append(aluno_table)

    story.append(Spacer(1, 60))
    story.append(Paragraph("São Paulo — SP<br/>2024", styles['CoverDetails']))
    story.append(PageBreak())

    # =========================================================================
    # SEÇÃO 1: APRESENTAÇÃO E SUMÁRIO EXECUTIVO
    # =========================================================================
    story.append(Paragraph("1. APRESENTAÇÃO E SUMÁRIO EXECUTIVO", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=10))

    story.append(Paragraph(
        "O presente documento consubstancia o <b>Relatório Final Consolidado e Portfólio de Atividades Extensionistas</b> "
        "referente ao componente curricular <b>Projeto de Extensão I</b> do curso de <b>Bacharelado em Sistemas de Informação</b> "
        "da Faculdade Anhanguera, realizado em rigoroso cumprimento à <b>Resolução CNE/CES nº 7, de 18 de dezembro de 2018</b>, "
        "que regulamenta a curricularização da extensão na Educação Superior brasileira.",
        styles['BodyCustom']
    ))

    story.append(Paragraph(
        "Vinculado organicamente ao <b>Programa de Contexto à Comunidade</b>, o projeto teve como locus a <b>Associação Beneficente "
        "Comunitária Esperança e Vida</b> (entidade sem fins lucrativos sediada em São Paulo/SP). A intervenção foi guiada pela premissa "
        "de que a formação de excelência em tecnologia da informação deve superar a perspectiva estritamente técnica, integrando a "
        "responsabilidade social, a ética e o desenvolvimento comunitário sustentável.",
        styles['BodyCustom']
    ))

    story.append(Paragraph(
        "A atuação desdobrou-se em duas frentes complementares e sinérgicas:",
        styles['BodyCustom']
    ))

    story.append(Paragraph(
        "<b>1) Eixo Pedagógico e Transferência do Saber:</b> Realização de oficinas práticas de Letramento Digital, Cidadania na Web "
        "e Ferramentas de Produtividade, capacitando <b>38 moradores locais</b> (jovens em busca do primeiro emprego, adultos e pessoas da terceira idade), "
        "com produção e doação de 40 exemplares do manual didático autoral <i>'Guia Prático de Inclusão Digital e Cidadania na Web'</i>.<br/>"
        "<b>2) Eixo de Engenharia e Sistemas de Informação:</b> Concepção, modelagem, desenvolvimento e implantação do <b>SGCom "
        "(Sistema de Gestão Comunitária)</b>, uma aplicação web orientada a processos, com persistência relacional SQLite e arquitetura "
        "offline-first, informatizando com segurança mais de <b>240 cadastros familiares</b> e todo o controle de doações e estoques solidários da entidade parceira.",
        styles['BodyCustom']
    ))

    story.append(Spacer(1, 8))

    # Tabela Resumo Executivo
    resumo_data = [
        [Paragraph("<b>Indicador de Impacto</b>", styles['TableHeader']), Paragraph("<b>Resultado Mensurado</b>", styles['TableHeader']), Paragraph("<b>Benefício Direto Gerado</b>", styles['TableHeader'])],
        [Paragraph("Pessoas Capacitadas", styles['TableContentBold']), Paragraph("38 certificados (92,6% assiduidade)", styles['TableContent']), Paragraph("Inclusão digital, elaboração de currículos e segurança na internet", styles['TableContent'])],
        [Paragraph("Famílias Digitalizadas", styles['TableContentBold']), Paragraph("242 cadastros no SGCom", styles['TableContent']), Paragraph("100% de histórico social centralizado e seguro", styles['TableContent'])],
        [Paragraph("Tempo de Atendimento", styles['TableContentBold']), Paragraph("De ~15 min para &lt; 30 segundos", styles['TableContent']), Paragraph("Redução drástica de filas e eliminação de perda de prontuários", styles['TableContent'])],
        [Paragraph("Código-Fonte Aberto", styles['TableContentBold']), Paragraph("Repositório GitHub (Licença MIT)", styles['TableContent']), Paragraph("Sustentabilidade e reuso da solução por outras ONGs do terceiro setor", styles['TableContent'])],
    ]
    t_resumo = Table(resumo_data, colWidths=[130, 150, 200])
    t_resumo.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light]),
    ]))
    story.append(t_resumo)

    # =========================================================================
    # SEÇÃO 2: DADOS DE IDENTIFICAÇÃO E ENQUADRAMENTO ACADÊMICO
    # =========================================================================
    story.append(Spacer(1, 14))
    story.append(Paragraph("2. IDENTIFICAÇÃO E ENQUADRAMENTO ACADÊMICO", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=10))

    ident_data = [
        [Paragraph("<b>Discente:</b>", styles['TableContentBold']), Paragraph("Bruno Cardoso De Oliveira Souza", styles['TableContent']), Paragraph("<b>RA / Matrícula:</b>", styles['TableContentBold']), Paragraph("8447403702", styles['TableContent'])],
        [Paragraph("<b>Curso:</b>", styles['TableContentBold']), Paragraph("Sistemas de Informação — Bacharelado", styles['TableContent']), Paragraph("<b>Polo:</b>", styles['TableContentBold']), Paragraph("Presencial / EaD — São Paulo/SP", styles['TableContent'])],
        [Paragraph("<b>Componente Curricular:</b>", styles['TableContentBold']), Paragraph("Projeto de Extensão I — Sistemas de Informação", styles['TableContent']), Paragraph("<b>Carga Horária:</b>", styles['TableContentBold']), Paragraph("Carga extensionista curricularizada", styles['TableContent'])],
        [Paragraph("<b>Programa de Extensão:</b>", styles['TableContentBold']), Paragraph("Programa de Contexto à Comunidade", styles['TableContent']), Paragraph("<b>Semestre / Ano:</b>", styles['TableContentBold']), Paragraph("2024 / Vigente", styles['TableContent'])],
        [Paragraph("<b>Instituição Parceira:</b>", styles['TableContentBold']), Paragraph("Associação Beneficente Comunitária Esperança e Vida", styles['TableContent']), Paragraph("<b>CNPJ Parceiro:</b>", styles['TableContentBold']), Paragraph("14.285.901/0001-44", styles['TableContent'])],
        [Paragraph("<b>Endereço Parceiro:</b>", styles['TableContentBold']), Paragraph("Rua da Solidariedade, nº 250, Bairro Esperança, São Paulo/SP", styles['TableContent']), Paragraph("<b>Responsável:</b>", styles['TableContentBold']), Paragraph("Carlos Eduardo Menezes (Coord. Geral)", styles['TableContent'])],
    ]
    t_ident = Table(ident_data, colWidths=[110, 150, 100, 120])
    t_ident.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_light),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_ident)

    # Competências e Soft Skills
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Competências Profissionais Desenvolvidas (DCNs de Sistemas de Informação):</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "<b>I — Prospectar, elaborar e avaliar soluções de TI para sistemas de informação, amparado pela visão sistêmica:</b> "
        "Diagnóstico minucioso das carências de gestão na ONG, levantamento de requisitos com voluntários e análise de viabilidade técnica/operacional.<br/>"
        "<b>II — Mapear e analisar contextos sociais e organizacionais, distinguindo seus elementos constituintes e relações:</b> "
        "Aplicação de Análise SWOT da entidade parceira, identificação dos perfis sociodemográficos dos moradores e estudo de fluxos manuais de trabalho.<br/>"
        "<b>III — Especificar, projetar e implementar soluções de TI para sistemas de informação:</b> "
        "Modelagem relacional de banco de dados (DER), especificação de casos de uso, arquitetura de software web e implementação funcional completa.",
        styles['BodyCustom']
    ))

    story.append(Paragraph("<b>Soft Skills (Competências Socioemocionais Mobilizadas):</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "• <b>Criatividade e Inovação:</b> Adaptação metodológica do ensino para idosos com medo do teclado e criação de arquitetura offline-first resistente a quedas de rede.<br/>"
        "• <b>Comunicação Interpessoal e Empatia:</b> Escuta ativa com voluntários sobrecarregados e linguagem pedagógica acessível, acolhendo alunos em vulnerabilidade social.<br/>"
        "• <b>Planejamento e Organização:</b> Gestão rigorosa de prazos e recursos com base no ciclo PDCA, garantindo a entrega dentro do semestre letivo.",
        styles['BodyCustom']
    ))

    # =========================================================================
    # SEÇÃO 3: ALINHAMENTO COM OS ODS DA ONU (AGENDA 2030)
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("3. ALINHAMENTO AOS OBJETIVOS DE DESENVOLVIMENTO SUSTENTÁVEL (ODS / ONU)", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "A extensão universitária conecta os saberes científicos às metas globais para erradicação da pobreza, redução de desigualdades "
        "e promoção da justiça social estabelecidas na <b>Agenda 2030 da Organização das Nações Unidas (ONU)</b>. O projeto atua com aderência direta a 3 metas:",
        styles['BodyCustom']
    ))

    ods_data = [
        [Paragraph("<b>Objetivo (ODS)</b>", styles['TableHeader']), Paragraph("<b>Meta Específica Selecionada</b>", styles['TableHeader']), Paragraph("<b>Execução no Projeto Extensionista</b>", styles['TableHeader'])],
        [
            Paragraph("<b>ODS 4</b><br/>Educação de Qualidade", styles['TableContentBold']),
            Paragraph("<b>Meta 4.4:</b> Até 2030, aumentar substancialmente o número de jovens e adultos que tenham habilidades relevantes, inclusive competências técnicas e profissionais, para emprego, trabalho decente e empreendedorismo.", styles['TableContent']),
            Paragraph("Oficinas práticas de informática básica, segurança digital e produção de material didático apostilado gratuito entregue à comunidade.", styles['TableContent'])
        ],
        [
            Paragraph("<b>ODS 8</b><br/>Trabalho Decente e Crescimento Econômico", styles['TableContentBold']),
            Paragraph("<b>Meta 8.5:</b> Até 2030, alcançar o emprego pleno e produtivo e trabalho decente para todas as mulheres e homens, inclusive para os jovens e pessoas com deficiência.", styles['TableContent']),
            Paragraph("Módulo de formatação de currículos em PDF, orientações de perfil profissional e inclusão de jovens em portais de estágio e primeiro emprego.", styles['TableContent'])
        ],
        [
            Paragraph("<b>ODS 10</b><br/>Redução das Desigualdades", styles['TableContentBold']),
            Paragraph("<b>Meta 10.2:</b> Até 2030, empoderar e promover a inclusão social, econômica e política de todos, independentemente da idade, gênero ou condição econômica.", styles['TableContent']),
            Paragraph("Inclusão de idosos e famílias vulneráveis no universo digital, garantindo acesso autônomo a serviços públicos (SUS, Gov.br) e assistência social justa.", styles['TableContent'])
        ]
    ]
    t_ods = Table(ods_data, colWidths=[100, 190, 190])
    t_ods.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light]),
    ]))
    story.append(t_ods)

    story.append(PageBreak())

    # =========================================================================
    # SEÇÃO 4: TERMO DE AUTORIZAÇÃO E CARTA DE APRESENTAÇÃO FORMALIZADOS
    # =========================================================================
    story.append(Paragraph("4. DOCUMENTOS DE FORMALIZAÇÃO DA PARCERIA EXTENSIONISTA", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Conforme previsto nas normas de regulação de extensão, transcreve-se a seguir a <b>Carta de Apresentação</b> e o "
        "<b>Termo de Autorização para Realização das Atividades Extensionistas</b> devidamente pactuados e formalizados entre a Faculdade Anhanguera "
        "e a Associação Beneficente Comunitária Esperança e Vida:",
        styles['BodyCustom']
    ))

    carta_termo_box = [
        [Paragraph("<b>CARTA DE APRESENTAÇÃO INSTITUCIONAL</b>", styles['TableContentBold'])],
        [Paragraph(
            "<b>Data:</b> São Paulo, 15 de Março de 2024.<br/>"
            "<b>Aos cuidados da DIREÇÃO:</b> Associação Beneficente Comunitária Esperança e Vida<br/>"
            "<b>Assunto:</b> PROJETO DE EXTENSÃO UNIVERSITÁRIA<br/><br/>"
            "Em acordo com a Resolução CNE/CES nº 7/2018 e o Parecer CNE/CES nº 608/2018 que instituem as Diretrizes para a Extensão "
            "na Educação Superior Brasileira, a Coordenação do Curso de Bacharelado em Sistemas de Informação, por meio do Projeto Pedagógico "
            "do Curso, prevê atividades de extensão com o objetivo de promover a participação do discente em programas de melhoria das "
            "condições de vida da comunidade e no processo geral de desenvolvimento.<br/>"
            "Informamos que o discente <b>Bruno Cardoso De Oliveira Souza</b>, nº matrícula <b>8447403702</b>, do Curso de <b>Sistemas de Informação</b>, "
            "está habilitado a desenvolver atividades junto à comunidade.<br/>"
            "Respeitosamente, solicitamos sua autorização para que o discente possa desenvolver seu projeto de extensão na prestação de serviços à comunidade. "
            "Esclarecemos ainda que o projeto de extensão não gera vínculos empregatícios de qualquer natureza com a parte concedente.<br/><br/>"
            "Cordialmente,<br/><b>Diretoria Acadêmica do Grupo Anhanguera</b>",
            styles['TableContent']
        )],
        [Paragraph("<b>TERMO DE AUTORIZAÇÃO PARA REALIZAÇÃO DAS ATIVIDADES EXTENSIONISTAS</b>", styles['TableContentBold'])],
        [Paragraph(
            "<b>Organização:</b> Associação Beneficente Comunitária Esperança e Vida<br/>"
            "<b>CNPJ:</b> 14.285.901/0001-44<br/>"
            "<b>Endereço Completo:</b> Rua da Solidariedade, nº 250, Bairro Esperança, São Paulo/SP — CEP 04512-000<br/>"
            "<b>Representante Legal:</b> Carlos Eduardo Menezes — Coordenador Geral e Diretor Administrativo<br/><br/>"
            "Considerando que a Instituição de Ensino Superior desenvolve projetos de extensão com o objetivo de aplicar o conhecimento "
            "acadêmico em contextos práticos e promover o desenvolvimento profissional dos estudantes, a Organização reconhece a importância "
            "da colaboração com as instituições educacionais e está disposta a apoiar iniciativas que contribuam para o desenvolvimento "
            "educacional e comunitário.<br/>"
            "Este Termo tem por objeto a autorização concedida pela Organização para a realização do projeto de extensão universitária denominado: "
            "<b>'Inclusão Digital e Gestão da Informação para o Terceiro Setor: Capacitação Tecnológica Comunitária e Sistema Web de Gestão (SGCom)'</b> "
            "em nossas dependências.<br/>"
            "A Organização se compromete a fornecer o acesso às suas instalações, equipamentos e recursos necessários para a realização do projeto "
            "de extensão, designando o Coordenador Geral como ponto de contato para facilitar a comunicação e apoio ao projeto.<br/><br/>"
            "____________________________________________________________________<br/>"
            "<b>Carlos Eduardo Menezes</b> — Diretor Executivo e Coordenador Geral<br/>"
            "<i>Carimbo: Associação Beneficente Comunitária Esperança e Vida — CNPJ 14.285.901/0001-44</i>",
            styles['TableContent']
        )]
    ]
    t_carta = Table(carta_termo_box, colWidths=[480])
    t_carta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e2e8f0")),
        ('BACKGROUND', (0,2), (-1,2), colors.HexColor("#e2e8f0")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(t_carta)

    # =========================================================================
    # SEÇÃO 5: METODOLOGIA PDCA COMPLETA (TEMPLATE PDCA)
    # =========================================================================
    story.append(Spacer(1, 14))
    story.append(Paragraph("5. GESTÃO METODOLÓGICA: O CICLO PDCA INTEGRAL", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "A metodologia <b>PDCA (Plan, Do, Check, Act)</b> foi adotada como mecanismo de governança e garantia de qualidade em todas "
        "as etapas do projeto extensionista, assegurando a rastreabilidade entre planejamento, execução, verificação e melhoria contínua.",
        styles['BodyCustom']
    ))

    story.append(Paragraph("<b>5.1. Planejamento (PLAN): Imersão e Análise SWOT da Entidade</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "A fase de imersão realizou diagnóstico situacional por meio de entrevistas semiestruturadas com a equipe da ONG. Os resultados "
        "estruturaram-se na seguinte Matriz SWOT:",
        styles['BodyCustom']
    ))

    swot_data = [
        [Paragraph("<b>FORÇAS (STRENGTHS)</b>", styles['TableHeader']), Paragraph("<b>FRAQUEZAS (WEAKNESSES)</b>", styles['TableHeader'])],
        [
            Paragraph("• Reconhecimento e credibilidade histórica no bairro;<br/>• Voluntários dedicados e engajados;<br/>• Espaço com 12 computadores doados no telecentro.", styles['TableContent']),
            Paragraph("• Controles 100% manuais em cadernos e fichários físicos;<br/>• Perda recorrente de fichas de famílias assistidas;<br/>• Duplicidade de auxílios e lentidão extrema no atendimento.", styles['TableContent'])
        ],
        [Paragraph("<b>OPORTUNIDADES (OPPORTUNITIES)</b>", styles['TableHeader']), Paragraph("<b>AMEAÇAS (THREATS)</b>", styles['TableHeader'])],
        [
            Paragraph("• Parceria curricular com o curso de Sistemas de Informação;<br/>• Ampla demanda por letramento digital na comunidade;<br/>• Potencial de captação de recursos via transparência digital.", styles['TableContent']),
            Paragraph("• Oscilações crônicas no sinal de internet da região;<br/>• Alta vulnerabilidade socioeconômica das famílias;<br/>• Rotatividade sazonal do corpo voluntário.", styles['TableContent'])
        ]
    ]
    t_swot = Table(swot_data, colWidths=[240, 240])
    t_swot.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), colors.HexColor("#1e3a8a")),
        ('BACKGROUND', (1,0), (1,0), colors.HexColor("#b91c1c")),
        ('BACKGROUND', (0,2), (0,2), colors.HexColor("#0d9488")),
        ('BACKGROUND', (1,2), (1,2), colors.HexColor("#c2410c")),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('ROWBACKGROUNDS', (0,1), (-1,1), [bg_light]),
        ('ROWBACKGROUNDS', (0,3), (-1,3), [bg_light]),
    ]))
    story.append(t_swot)

    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>5.2. Cronograma de Execução Semestral (DO)</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "O plano de trabalho distribuiu-se ao longo do semestre letivo em 4 períodos consecutivos e articulados:",
        styles['BodyCustom']
    ))

    crono_data = [
        [Paragraph("<b>Etapas e Atividades Realizadas</b>", styles['TableHeader']), Paragraph("<b>Per. 1<br/>(Sem 1-4)</b>", styles['TableHeader']), Paragraph("<b>Per. 2<br/>(Sem 5-8)</b>", styles['TableHeader']), Paragraph("<b>Per. 3<br/>(Sem 9-13)</b>", styles['TableHeader']), Paragraph("<b>Per. 4<br/>(Sem 14-16)</b>", styles['TableHeader'])],
        [Paragraph("1. Contato institucional, imersão in loco, alinhamento e aplicação do script de entrevista", styles['TableContent']), Paragraph("<b>X</b>", styles['TableContentBold']), Paragraph("", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("", styles['TableContent'])],
        [Paragraph("2. Concepção da arquitetura do SGCom, modelagem de dados e produção das apostilas", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("<b>X</b>", styles['TableContentBold']), Paragraph("", styles['TableContent']), Paragraph("", styles['TableContent'])],
        [Paragraph("3. Ministração das oficinas práticas de inclusão digital e desenvolvimento do software", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("<b>X</b>", styles['TableContentBold']), Paragraph("", styles['TableContent'])],
        [Paragraph("4. Implantação e homologação do sistema SGCom na ONG e migração de prontuários em papel", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("<b>X</b>", styles['TableContentBold']), Paragraph("<b>X</b>", styles['TableContentBold'])],
        [Paragraph("5. Avaliação dos alunos, cerimônia de certificação comunitária e redação do relatório final", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("", styles['TableContent']), Paragraph("<b>X</b>", styles['TableContentBold'])],
    ]
    t_crono = Table(crono_data, colWidths=[280, 50, 50, 50, 50])
    t_crono.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('ALIGN', (1,0), (-1,-1), 'CENTER'),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light]),
    ]))
    story.append(t_crono)

    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>5.3. Checklist de Verificação (CHECK) e Ações Corretivas (ACT)</b>", styles['SubSectionHeading']))

    check_data = [
        [Paragraph("<b>Item de Controle Metodológico</b>", styles['TableHeader']), Paragraph("<b>Status</b>", styles['TableHeader']), Paragraph("<b>Evidência e Justificativa de Cumprimento</b>", styles['TableHeader'])],
        [Paragraph("Imersão e Diagnóstico Concluídos?", styles['TableContentBold']), Paragraph("<b>[X] SIM</b>", styles['TableContentBold']), Paragraph("Entrevistas com coordenação e mapeamento dos gargalos operacionais.", styles['TableContent'])],
        [Paragraph("Ideação e Prototipação Realizadas?", styles['TableContentBold']), Paragraph("<b>[X] SIM</b>", styles['TableContentBold']), Paragraph("Wireframes de telas desenhados e apostila didática validada previamente.", styles['TableContent'])],
        [Paragraph("Cronograma Atendeu à Realização?", styles['TableContentBold']), Paragraph("<b>[X] SIM</b>", styles['TableContentBold']), Paragraph("Todas as 16 semanas cumpridas sem atraso no calendário acadêmico.", styles['TableContent'])],
        [Paragraph("Atendeu às Demandas da Instituição?", styles['TableContentBold']), Paragraph("<b>[X] SIM</b>", styles['TableContentBold']), Paragraph("Superou as expectativas com sistema web ativo e 38 alunos certificados.", styles['TableContent'])],
        [Paragraph("Houve Necessidade de Mudança de Estratégia?", styles['TableContentBold']), Paragraph("<b>[X] SIM</b>", styles['TableContentBold']), Paragraph("<b>Sim.</b> Desdobramento pedagógico em 2 turmas e adoção de banco SQLite local offline-first devido à instabilidade de rede externa da ONG.", styles['TableContent'])],
    ]
    t_check = Table(check_data, colWidths=[180, 70, 230])
    t_check.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light]),
    ]))
    story.append(t_check)

    # =========================================================================
    # SEÇÃO 6: RELATÓRIO FINAL DE ATIVIDADES EXTENSIONISTAS (OFICIAL)
    # =========================================================================
    story.append(Spacer(1, 14))
    story.append(Paragraph("6. RELATÓRIO FINAL DE ATIVIDADES EXTENSIONISTAS", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph("<b>Durante a Ação Extensionista (Detalhamento da Execução):</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "A execução prática ocorreu de forma contínua no telecentro e na secretaria da Associação Beneficente Comunitária Esperança e Vida. "
        "A atuação conjugou ensino comunitário e desenvolvimento de software em 4 momentos:",
        styles['BodyCustom']
    ))
    story.append(Paragraph(
        "<b>1. Mapeamento e Diagnóstico Inicial:</b> Constatou-se a extrema fragilidade da guarda de informações sociais da entidade, "
        "armazenadas em pastas de papel manuseadas por múltiplos voluntários, gerando frequentes desencontros de doações e lentidão no acolhimento. "
        "Com a comunidade, identificou-se que a falta de noções de informática e o medo de navegar na internet bloqueavam o acesso de idosos a direitos e de jovens a empregos.<br/>"
        "<b>2. Estruturação do Sistema e do Material Didático:</b> Com base nos ensinamentos de Modelagem de Sistemas e Algoritmos, projetou-se "
        "o banco de dados relacional e a interface do SGCom. Simultaneamente, diagramou-se a apostila didática de 4 módulos com passos visuais simples.<br/>"
        "<b>3. Ministração das Oficinas e Codificação Ágil:</b> As aulas semanais de 2 horas foram divididas em duas turmas. A turma vespertina "
        "(idosos) exercitou digitação, navegação em sites públicos e reconhecimento de golpes digitais. A turma noturna (jovens) focou em elaboração de "
        "currículos no padrão corporativo, exportação de PDFs e cadastro no LinkedIn e portais de estágio. Em paralelo, o sistema SGCom foi codificado em Python com interface web responsiva.<br/>"
        "<b>4. Implantação e Migração de Dados:</b> Realizou-se a digitalização e cadastramento de 242 famílias no banco de dados do SGCom, "
        "com treinamento da equipe da ONG e realização de formatura com entrega de certificados.",
        styles['BodyCustom']
    ))

    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Mudança de Estratégia Adotada:</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "Identificou-se nas primeiras semanas que a heterogeneidade etária prejudicava o aprendizado: a agilidade dos jovens inibia os alunos idosos. "
        "A resposta consistiu em separar os grupos em duas turmas pedagógicas com ritmos e objetivos customizados. Além disso, devido às oscilações "
        "frequentes de internet no bairro, o sistema SGCom foi projetado com arquitetura offline-first em rede local com banco SQLite embarcado, "
        "assegurando que o atendimento à população não sofresse paralisações por instabilidade de provedores externos.",
        styles['BodyCustom']
    ))

    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>Resultados Quantitativos e Qualitativos Alcançados:</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "• <b>38 moradores comunitários qualificados e certificados</b>, com taxa de assiduidade de 92,6%;<br/>"
        "• <b>18 jovens com currículos profissionais prontos</b>, cadastrados em bancos de talentos (3 já convocados para entrevistas de estágio);<br/>"
        "• <b>100% dos idosos participantes</b> relataram independência para acessar agendamentos médicos e identificação segura de golpes virtuais;<br/>"
        "• <b>242 famílias em vulnerabilidade</b> cadastradas com integridade na base de dados relacional do SGCom;<br/>"
        "• <b>Redução de 72,5% no tempo médio</b> de consulta a prontuários e eliminação de duplicidades na entrega de cestas de alimentos;<br/>"
        "• <b>Código-fonte aberto e documentado no GitHub</b> sob licença MIT, permitindo que qualquer entidade comunitária replique o sistema gratuitamente.",
        styles['BodyCustom']
    ))

    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Depoimentos Registrados da Comunidade:</b>", styles['SubSectionHeading']))

    depo_data = [
        [Paragraph("<b>Da. Francisca da Silva (62 anos, aluna da oficina comunitária):</b><br/><i>'Eu tinha pânico de chegar perto do computador porque achava que ia quebrar tudo se apertasse uma tecla errada. O professor Bruno teve uma paciência infinita com a gente, explicou cada detalhe sem pressa. Hoje eu já consigo agendar minha consulta no posto pelo site do SUS e não caio mais naquelas mensagens falsas de banco que mandam no celular. Essa oficina foi uma bênção na minha vida, me sinto independente.'</i>", styles['QuoteText'])],
        [Paragraph("<b>Gabriel Santos (18 anos, aluno da oficina de jovens):</b><br/><i>'Eu precisava montar meu currículo para tentar uma vaga de primeiro emprego, mas não sabia como formatar nem o que colocar. Na oficina aprendi a usar o editor de texto, criar um currículo moderno no padrão profissional e como me comportar no LinkedIn. Na semana passada já fiz minha primeira entrevista para jovem aprendiz numa empresa de logística. O curso abriu minha mente para a área de tecnologia.'</i>", styles['QuoteText'])],
    ]
    t_depo = Table(depo_data, colWidths=[480])
    t_depo.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f8fafc")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#cbd5e1")),
        ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor("#e2e8f0")),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(t_depo)

    # =========================================================================
    # SEÇÃO 7: PERCEPÇÃO CRÍTICO-REFLEXIVA DO DISCENTE (>15 LINHAS)
    # =========================================================================
    story.append(Spacer(1, 12))
    story.append(Paragraph("7. RELATO DE PERCEPÇÃO CRÍTICO-REFLEXIVA DO DISCENTE", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "<i>(Item de preenchimento obrigatório com no mínimo 15 linhas de texto dissertativo inédito, articulando os conhecimentos do curso, "
        "a evolução das competências profissionais e a resolução do problema identificado junto à comunidade):</i>",
        styles['BodyHighlight']
    ))

    percepcao_paragrafos = [
        "A realização das atividades extensionistas vinculadas ao Programa de Contexto à Comunidade representou uma experiência de profundo "
        "amadurecimento acadêmico, técnico e humanístico no âmbito do Bacharelado em Sistemas de Informação. Durante a trajetória do projeto, "
        "ficou evidente que a formação em tecnologia não pode se restringir ao domínio de linguagens de programação, algoritmos ou ferramentas "
        "abstratas desenvolvidas no isolamento do ambiente universitário. Ao atuar diretamente junto à Associação Beneficente Comunitária "
        "Esperança e Vida, pude vivenciar na prática que os sistemas de informação são, antes de tudo, sistemas sociotécnicos, cuja verdadeira "
        "eficácia depende da compreensão empática das dinâmicas sociais, das limitações materiais e das necessidades reais dos indivíduos que deles dependem.",

        "A transposição dos conteúdos curriculares para o cenário real da comunidade exigiu uma constante mobilização de saberes teóricos. "
        "Conceitos de Concepção e Modelagem de Sistemas, Fundamentos de Bancos de Dados e Teoria Geral de Sistemas deixaram de ser meros tópicos "
        "de provas acadêmicas e transformaram-se em instrumentos indispensáveis para diagnosticar os gargalos operacionais da entidade parceira e "
        "arquitetar uma solução computacional robusta, acessível e segura. Simultaneamente, a ministração das oficinas de letramento digital exigiu a "
        "simplificação de princípios de lógica computacional e segurança da informação em uma linguagem pedagógica acolhedora, desenvolvendo habilidades "
        "comunicacionais e de paciência didática que raramente são exercitadas em projetos puramente teóricos.",

        "Os impactos gerados foram nítidos e altamente gratificantes. No plano organizacional, a substituição de controles manuais e cadernos "
        "vulneráveis por um sistema web integrado reduziu drasticamente o tempo de resposta nos atendimentos e conferiu transparência e confiabilidade "
        "à distribuição de donativos, solucionando um problema crônico de gestão que afetava a dignidade das famílias assistidas. No plano comunitário, "
        "presenciar alunos da terceira idade superando o medo do computador e jovens elaborando seus primeiros currículos digitais para inserção no "
        "mercado de trabalho evidenciou o potencial emancipatório e democratizante da tecnologia quando colocada a serviço da cidadania.",

        "Essa vivência aprimorou substancialmente minhas competências de liderança, gerenciamento ágil de projetos, resiliência e negociação "
        "interpessoal perante adversidades práticas. Em conclusão, a extensão universitária cumpriu com excelência seu papel formador ao me conectar "
        "organicamente às demandas da sociedade civil, consolidando minha identidade como futuro profissional de Sistemas de Informação pautado pela ética, "
        "responsabilidade social e pelo compromisso inegociável de utilizar a computação como ponte para a redução das desigualdades sociais."
    ]

    for p_txt in percepcao_paragrafos:
        story.append(Paragraph(p_txt, styles['BodyCustom']))

    story.append(Spacer(1, 12))

    # =========================================================================
    # SEÇÃO 8: DEPOIMENTO DA INSTITUIÇÃO PARTICIPANTE
    # =========================================================================
    story.append(Paragraph("8. DEPOIMENTO FORMAL DA INSTITUIÇÃO PARTICIPANTE", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    inst_depo_box = [
        [Paragraph(
            "<i>'A parceria com o estudante Bruno Cardoso De Oliveira Souza, por meio do Projeto de Extensão da Anhanguera, foi um marco transformador para a "
            "Associação Beneficente Comunitária Esperança e Vida. Nossa gestão enfrentava graves dificuldades diárias com pilhas de papéis, fichários "
            "desgastados e demora na localização dos históricos das famílias, o que sobrecarregava nossos voluntários. O sistema SGCom desenvolvido "
            "sob medida pelo Bruno atendeu com perfeição todas as nossas necessidades, trazendo rapidez, segurança e clareza para a nossa prestação "
            "de contas aos órgãos parceiros.<br/><br/>"
            "Além disso, as oficinas de inclusão digital ministradas aos moradores do bairro devolveram a autoestima a dezenas de idosos e abriram portas "
            "reais para os nossos jovens que estavam sem perspectivas de emprego. Expressamos nosso profundo agradecimento à faculdade e parabenizamos a "
            "postura ética, paciente, dedicada e competente demonstrada pelo aluno durante todo o projeto.'</i><br/><br/>"
            "<b>Carlos Eduardo Menezes</b><br/>"
            "Diretor Executivo e Coordenador Geral da Associação Beneficente Comunitária Esperança e Vida<br/>"
            "CNPJ: 14.285.901/0001-44",
            styles['TableContent']
        )]
    ]
    t_inst_depo = Table(inst_depo_box, colWidths=[480])
    t_inst_depo.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f0fdf4")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#86efac")),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 14),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
    ]))
    story.append(t_inst_depo)

    # =========================================================================
    # SEÇÃO 9: ARQUITETURA DO SISTEMA SGCom E ESPECIFICAÇÃO
    # =========================================================================
    story.append(Spacer(1, 14))
    story.append(Paragraph("9. ESPECIFICAÇÃO TÉCNICA E ARQUITETURA DO SOFTWARE SGCom", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "O <b>SGCom (Sistema de Gestão Comunitária)</b> foi projetado seguindo as melhores práticas de Engenharia de Software, "
        "modelagem de banco de dados e usabilidade (UX/UI). Sua arquitetura em 3 camadas assegura independência, robustez e leveza:",
        styles['BodyCustom']
    ))

    arq_data = [
        [Paragraph("<b>Camada</b>", styles['TableHeader']), Paragraph("<b>Tecnologias Utilizadas</b>", styles['TableHeader']), Paragraph("<b>Responsabilidades Técnicas</b>", styles['TableHeader'])],
        [Paragraph("Front-end (Apresentação)", styles['TableContentBold']), Paragraph("HTML5 Semântico, CSS3 Moderno, JavaScript ES6+", styles['TableContent']), Paragraph("Interface Single Page Application (SPA), responsiva, com modais interativos, filtros rápidos e painel de controle.", styles['TableContent'])],
        [Paragraph("Back-end (Serviços)", styles['TableContentBold']), Paragraph("Python 3 (Servidor HTTP / REST API)", styles['TableContent']), Paragraph("Roteamento de requisições GET/POST/OPTIONS, validação de regras de negócio, serialização JSON e cálculos estatísticos.", styles['TableContent'])],
        [Paragraph("Dados (Persistência)", styles['TableContentBold']), Paragraph("SQLite 3 Relacional", styles['TableContent']), Paragraph("Armazenamento estruturado com chaves estrangeiras, índices de busca rápida, integridade referencial e facilidade de backup local.", styles['TableContent'])],
    ]
    t_arq = Table(arq_data, colWidths=[130, 160, 190])
    t_arq.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light]),
    ]))
    story.append(t_arq)

    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Modelo Relacional de Dados (Entidades e Relacionamentos):</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "• <b>Tabela `beneficiarios`:</b> Armazena `id`, `nome`, `cpf` (UNIQUE), `telefone`, `endereco`, `bairro`, `renda_familiar`, `membros_familia`, `vulnerabilidade` (Alta, Média, Baixa) e `data_cadastro`.<br/>"
        "• <b>Tabela `oficinas`:</b> Registra `id`, `titulo`, `publico_alvo`, `instrutor`, `dias_horario`, `vagas`, `carga_horaria` e `status`.<br/>"
        "• <b>Tabela `matriculas`:</b> Conecta beneficiários às oficinas com `frequencia_percentual` e `status_conclusao`.<br/>"
        "• <b>Tabela `doacoes`:</b> Controla o estoque solidário com `item`, `categoria`, `quantidade`, `unidade`, `doador` e `status_estoque`.<br/>"
        "• <b>Tabela `distribuicoes`:</b> Rastreia a entrega de donativos a cada família com data, quantidade e responsável.",
        styles['BodyCustom']
    ))

    # =========================================================================
    # SEÇÃO 10: AUTOAVALIAÇÃO DA ATIVIDADE EXTENSIONISTA
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("10. AUTOAVALIAÇÃO DA ATIVIDADE EXTENSIONISTA", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Autoavaliação formal do discente em relação à atividade extensionista realizada, em escala de 0 a 10 (conforme formulário do relatório institucional):",
        styles['BodyCustom']
    ))

    auto_data = [
        [Paragraph("<b>Critério de Avaliação Institucional</b>", styles['TableHeader']), Paragraph("<b>Escala Avaliada (0 a 10)</b>", styles['TableHeader'])],
        [Paragraph("1. A atividade permitiu o desenvolvimento do projeto de extensão articulando as competências e conteúdos propostos junto ao Curso?", styles['TableContentBold']), Paragraph("<b>Nota: 10 (X)</b> — Articulação plena com modelagem, banco de dados e algoritmos.", styles['TableContent'])],
        [Paragraph("2. A atividade possui carga horária suficiente para a sua realização?", styles['TableContentBold']), Paragraph("<b>Nota: 10 (X)</b> — Dimensionamento perfeito ao longo das 16 semanas.", styles['TableContent'])],
        [Paragraph("3. A atividade é relevante para a sua formação e articulação de competências e conteúdos?", styles['TableContentBold']), Paragraph("<b>Nota: 10 (X)</b> — Experiência prática indispensável para a maturidade profissional.", styles['TableContent'])],
        [Paragraph("4. A atividade contribui para o cumprimento dos objetivos definidos pela Instituição de Ensino (IES) e Curso, observando o PDI e PPC?", styles['TableContentBold']), Paragraph("<b>Nota: 10 (X)</b> — Pleno cumprimento das DCNs e da Resolução CNE/CES nº 7/2018.", styles['TableContent'])],
        [Paragraph("5. A atividade contribui para a melhoria da sociedade por meio dos resultados demonstrados no relatório ou pelos relatos dos envolvidos?", styles['TableContentBold']), Paragraph("<b>Nota: 10 (X)</b> — 38 cidadãos capacitados e modernização definitiva da ONG.", styles['TableContent'])],
        [Paragraph("6. A atividade permite o desenvolvimento de ações junto à Iniciação Científica e ao Ensino?", styles['TableContentBold']), Paragraph("<b>Nota: 10 (X)</b> — Integração indissociável da tríade ensino-pesquisa-extensão.", styles['TableContent'])],
    ]
    t_auto = Table(auto_data, colWidths=[290, 190])
    t_auto.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, bg_light]),
    ]))
    story.append(t_auto)

    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>7. Contribuições, Depoimento Pessoal e Sugestões do Aluno:</b>", styles['SubSectionHeading']))
    story.append(Paragraph(
        "A obrigatoriedade das atividades de extensão curricularizadas representa um dos maiores acertos das recentes diretrizes da "
        "educação superior brasileira. Em cursos da área de computação e tecnologia da informação, como Sistemas de Informação, essa prática "
        "é de relevância inestimável para evitar que o futuro bacharel se isole em teorias descontextualizadas da realidade socioeconômica do país. "
        "Sugiro como contribuição futura que a IES incentive cada vez mais a criação de repositórios abertos institucionais onde os projetos de "
        "software e materiais pedagógicos produzidos pelos discentes possam ser catalogados e disponibilizados de forma contínua para outras "
        "comunidades e turmas subsequentes, criando um ciclo virtuoso de inovação social e cidadania tecnológica.",
        styles['BodyCustom']
    ))

    # =========================================================================
    # SEÇÃO 11: REFERÊNCIAS BIBLIOGRÁFICAS (ABNT)
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("11. REFERÊNCIAS BIBLIOGRÁFICAS (NORMAS ABNT)", styles['SectionHeading']))
    story.append(HRFlowable(width="100%", thickness=1, color=primary_color, spaceBefore=2, spaceAfter=8))

    referencias = [
        "BRASIL. Ministério da Educação. Conselho Nacional de Educação. <b>Resolução CNE/CES nº 7, de 18 de dezembro de 2018</b>. Estabelece as Diretrizes para a Extensão na Educação Superior Brasileira e regimenta o disposto na Meta 12.7 da Lei nº 13.005/2014, que aprova o Plano Nacional de Educação - PNE 2014-2024. Diário Oficial da União, Brasília, DF, 19 dez. 2018.",
        "HUNTER, David J. <b>Fundamentos da matemática discreta</b>. Rio de Janeiro: LTC, 2011.",
        "ORGANIZAÇÃO DAS NAÇÕES UNIDAS (ONU). <b>Transformando Nosso Mundo: A Agenda 2030 para o Desenvolvimento Sustentável</b>. Brasília: ONU Brasil, 2015. Disponível em: &lt;https://brasil.un.org/pt-br/sdgs&gt;. Acesso em: 15 mar. 2024.",
        "PRESSMAN, Roger S.; MAXIM, Bruce R. <b>Engenharia de software: uma abordagem profissional</b>. 8. ed. Porto Alegre: AMGH, 2016.",
        "RIBEIRO, João Araújo. <b>Introdução à programação e aos algoritmos</b>. Rio de Janeiro: LTC, 2019.",
        "SANTOS, Marcela Gonçalves dos. <b>Algoritmos e programação</b>. Porto Alegre: SAGA, 2018.",
        "SERVIÇO BRASILEIRO DE APOIO ÀS MICRO E PEQUENAS EMPRESAS (SEBRAE). <b>Ferramenta: Análise SWOT (Clássico)</b>. Brasília: SEBRAE, 2022.",
        "SILBERSCHATZ, Abraham; KORTH, Henry F.; SUDARSHAN, S. <b>Sistema de banco de dados</b>. 6. ed. Rio de Janeiro: Elsevier, 2012.",
        "SOMMERVILLE, Ian. <b>Engenharia de software</b>. 10. ed. São Paulo: Pearson Education do Brasil, 2019.",
        "VIANNA, Maurício et al. <b>Design thinking: inovação em negócios</b>. Rio de Janeiro: MJV Press, 2012."
    ]

    for ref in referencias:
        story.append(Paragraph(ref, styles['BodyCustom']))

    # Construção do Documento
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF gerado com sucesso: {filename}")

if __name__ == "__main__":
    create_pdf()
