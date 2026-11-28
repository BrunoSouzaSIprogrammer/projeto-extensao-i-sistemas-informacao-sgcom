# Projeto de Extensão Universitária I — Sistemas de Informação
### Programa de Contexto à Comunidade | Bacharelado em Sistemas de Informação (UNIDERP Universidade Anhanguera — Uberlândia/MG)

[![Python 3](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57.svg?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![ODS ONU](https://img.shields.io/badge/ODS-4_%7C_8_%7C_10-E5243B.svg)](https://brasil.un.org/pt-br/sdgs)
[![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo%20com%20Excel%C3%AAncia-success.svg)]()
[![Licença](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📌 Visão Geral do Projeto

Este repositório contém a documentação acadêmica completa, os relatórios oficiais e o software desenvolvido no âmbito do **Projeto de Extensão I** do curso de **Bacharelado em Sistemas de Informação**, em observância à **Resolução CNE/CES nº 7/2018** (Curricularização da Extensão no Ensino Superior Brasileiro).

### 🎯 Tema do Trabalho
> **"Inclusão Digital e Gestão da Informação para o Terceiro Setor: Capacitação Tecnológica Comunitária e Desenvolvimento do Sistema Web de Gestão Comunitária (SGCom)"**

* **Discente Extensionista:** Bruno Cardoso De Oliveira Souza
* **Matrícula / RA:** 8447403702
* **Professora Orientadora:** Vanice Dalto
* **Instituição de Ensino Superior (IES):** UNIDERP Universidade Anhanguera — Polo Uberlândia/MG
* **Instituição Parceira:** Associação Beneficente Comunitária Esperança e Vida (Entidade Sem Fins Lucrativos - Terceiro Setor)
* **Ponto Focal Institucional:** Carlos Eduardo Menezes (Coordenador Geral e Administrativo)
* **Local de Execução:** Telecentro Comunitário e Secretaria da Associação — Rua da Solidariedade, nº 250, Bairro Esperança, Uberlândia/MG.

---

## 🌍 Alinhamento aos Objetivos de Desenvolvimento Sustentável (ODS da ONU)

O projeto foi estruturado para gerar impacto real e mensurável em consonância com a **Agenda 2030 da ONU**:

| ODS | Meta | Ação Prática Extensionista |
| :--- | :--- | :--- |
| **ODS 4: Educação de Qualidade** | **Meta 4.4:** Aumentar substancialmente o número de jovens e adultos com competências técnicas e profissionais para emprego e empreendedorismo. | Ministração de oficinas de letramento digital, informática básica, segurança online e produção de apostilas didáticas gratuitas. |
| **ODS 8: Trabalho Decente e Crescimento Econômico** | **Meta 8.5:** Alcançar o emprego pleno, produtivo e trabalho decente para jovens e adultos. | Elaboração de currículos profissionais formatados em PDF, cadastro em portais de vagas (CIEE, LinkedIn) e simulações de entrevistas. |
| **ODS 10: Redução das Desigualdades** | **Meta 10.2:** Empoderar e promover a inclusão social, econômica e política de todos, independente de idade ou vulnerabilidade. | Democratização do acesso à tecnologia para idosos, redução da exclusão digital e eliminação de burocracias sociais na ONG. |

---

## 🛠️ O Sistema SGCom (Sistema de Gestão Comunitária)

Para além da capacitação humana, o projeto diagnosticou que a ONG parceira realizava todos os seus controles de famílias atendidas e doações de forma manual em livros de papel, sofrendo com perda de dados, lentidão e risco de duplicidade de benefícios. 

Como resposta prática de Engenharia e Sistemas de Informação, foi especificado, modelado e implementado o **SGCom**:

### Funcionalidades do Software:
1. **Painel Gerencial (Dashboard):** Visão sintética dos atendimentos, famílias cadastradas, alunos certificados e metas dos ODS em tempo real.
2. **Módulo de Famílias & Beneficiários:** Cadastro social com classificação automática de grau de vulnerabilidade, busca instantânea e histórico de auxílios.
3. **Módulo de Oficinas Comunitárias:** Controle de turmas, vagas, horários e emissão de listas de presença e frequência.
4. **Módulo de Donativos & Estoque Solidário:** Rastreabilidade de entradas (cestas básicas, agasalhos, equipamentos) e baixas de estoque sem duplicidade.
5. **Arquitetura Offline-First:** Servidor local integrado com SQLite que garante operação contínua mesmo em momentos de queda de internet na entidade.

---

## 🚀 Como Executar o Sistema SGCom Localmente

O software foi desenvolvido utilizando a biblioteca padrão do Python e tecnologias web nativas, sem dependência de instalações complexas:

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/BrunoSouzaSIprogrammer/projeto-extensao-i-sistemas-informacao-sgcom.git
   cd projeto-extensao-i-sistemas-informacao-sgcom/sgcom-sistema
   ```

2. **Inicialize o Banco de Dados:**
   ```bash
   python database.py
   ```

3. **Inicie o Servidor Web:**
   ```bash
   python server.py
   ```
   *(O script seleciona automaticamente uma porta livre — padrão `5000` — e abre a página no seu navegador padrão).*

4. **Acesso no Navegador:**
   Acesse: [http://localhost:5000](http://localhost:5000) (ou a porta exibida no terminal)

---

## 📂 Estrutura de Arquivos do Repositório

```text
├── PROJETO DE EXTENSÃO I - SISTEMAS DE INFORMAÇÃO_BACHARELADO_REL_FIN_ATIV_EXT.docx # Relatório Final Oficial IES (preenchido)
├── PROJETO DE EXTENSÃO I - SISTEMAS DE INFORMAÇÃO_BACHARELADO_REL_FIN_ATIV_EXT.pdf  # Relatório Final Oficial IES (PDF 1:1)
├── 1689021790671.docx                 # Template PDCA preenchido integralmente
├── 1689021798229.docx                 # Modelo anterior do Relatório Final preenchido
├── 1706616115025.docx                 # Carta de Apresentação e Termo de Autorização assinado
├── 1712149943373.pdf                  # Manual de Atividades Extensionistas (Diretrizes da IES)
├── Projeto_de_Extensao_I_Sistemas_de_Informacao_Portfolio_Final.pdf # Documento Consolidado em PDF para Portfólio
├── build_portfolio_pdf.py             # Script gerador do PDF de portfólio
├── LICENSE                            # Licença MIT
├── .gitignore                         # Arquivos ignorados no versionamento
├── README.md                          # Apresentação do repositório no GitHub
│
├── material-didatico/
│   └── Guia_Pratico_Inclusao_Digital.md # Apostila e material pedagógico das oficinas
│
└── sgcom-sistema/                     # Código-fonte completo da aplicação web
    ├── database.py                    # Camada de dados SQLite (gera e popula sgcom.db automaticamente)
    ├── server.py                      # Servidor HTTP / API REST nativo em Python
    └── static/
        ├── index.html                 # Interface Single Page Application (SPA)
        ├── style.css                  # Folha de estilos moderna e responsiva
        └── app.js                     # Lógica interativa de front-end
```

---

## 🎓 Competências e Habilidades Articuladas (DCNs)

* **Competência I:** Prospectar, elaborar e avaliar soluções de TI para sistemas de informação, amparado pela visão sistêmica.
* **Competência II:** Mapear e analisar contextos sociais e organizacionais, distinguindo seus elementos constituintes e relações.
* **Competência III:** Especificar, projetar e implementar soluções de TI para sistemas de informação.
* **Soft Skills:** Empatia, escuta ativa, liderança pedagógica, gerenciamento de projetos ágeis e resiliência.

---

## 📄 Licença

Este projeto é distribuído sob a licença **MIT** para o código-fonte e **Creative Commons BY-NC 4.0** para o material didático.

