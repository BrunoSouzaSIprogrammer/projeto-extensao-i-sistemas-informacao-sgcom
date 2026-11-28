"""
database.py - Módulo de Banco de Dados do SGCom (Sistema de Gestão Comunitária)
Desenvolvido para o Projeto de Extensão I - Bacharelado em Sistemas de Informação
Instituição Parceira: Associação Beneficente Comunitária Esperança e Vida
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "sgcom.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Tabela de Beneficiários
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS beneficiarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cpf TEXT UNIQUE NOT NULL,
        telefone TEXT,
        endereco TEXT,
        bairro TEXT,
        renda_familiar REAL,
        membros_familia INTEGER,
        vulnerabilidade TEXT,
        data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    # Tabela de Oficinas
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS oficinas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        publico_alvo TEXT,
        instrutor TEXT,
        dias_horario TEXT,
        vagas INTEGER,
        carga_horaria INTEGER,
        status TEXT DEFAULT 'Ativa'
    );
    """)

    # Tabela de Matrículas em Oficinas
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS matriculas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        beneficiario_id INTEGER,
        oficina_id INTEGER,
        frequencia_percentual REAL DEFAULT 100.0,
        status TEXT DEFAULT 'Concluído',
        FOREIGN KEY (beneficiario_id) REFERENCES beneficiarios(id),
        FOREIGN KEY (oficina_id) REFERENCES oficinas(id)
    );
    """)

    # Tabela de Doações (Estoque)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item TEXT NOT NULL,
        categoria TEXT,
        quantidade INTEGER,
        unidade TEXT,
        doador TEXT,
        data_entrada TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        status_estoque TEXT DEFAULT 'Disponível'
    );
    """)

    # Tabela de Distribuições
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS distribuicoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        doacao_id INTEGER,
        beneficiario_id INTEGER,
        quantidade INTEGER,
        data_saida TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        responsavel TEXT,
        FOREIGN KEY (doacao_id) REFERENCES doacoes(id),
        FOREIGN KEY (beneficiario_id) REFERENCES beneficiarios(id)
    );
    """)

    # Seed inicial se vazio
    cursor.execute("SELECT COUNT(*) FROM beneficiarios")
    if cursor.fetchone()[0] == 0:
        seed_data(cursor)

    conn.commit()
    conn.close()

def seed_data(cursor):
    beneficiarios = [
        ("Francisca da Silva", "123.456.789-01", "(11) 98765-4321", "Rua das Flores, 120", "Bairro Esperança", 1412.00, 4, "Alta"),
        ("Gabriel Santos", "234.567.890-12", "(11) 97654-3210", "Av. Central, 450", "Bairro Esperança", 1800.00, 3, "Média"),
        ("Maria Aparecida Souza", "345.678.901-23", "(11) 96543-2109", "Travessa Paz, 33", "Jardim Progresso", 1200.00, 5, "Alta"),
        ("Lucas Oliveira", "456.789.012-34", "(11) 95432-1098", "Rua do Sol, 88", "Bairro Esperança", 2100.00, 2, "Baixa"),
        ("Ana Paula Ribeiro", "567.890.123-45", "(11) 94321-0987", "Rua da Amizade, 15", "Vila Nova", 1550.00, 4, "Média"),
        ("Sebastião Ferreira", "678.901.234-56", "(11) 93210-9876", "Av. das Palmeiras, 302", "Bairro Esperança", 1412.00, 2, "Alta"),
        ("Camila Mendes", "789.012.345-67", "(11) 92109-8765", "Rua Esperança, 77", "Jardim Progresso", 1950.00, 3, "Média"),
        ("José Carlos Pereira", "890.123.456-78", "(11) 91098-7654", "Rua Boa Vista, 410", "Bairro Esperança", 1300.00, 6, "Alta")
    ]
    cursor.executemany("""
    INSERT INTO beneficiarios (nome, cpf, telefone, endereco, bairro, renda_familiar, membros_familia, vulnerabilidade)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, beneficiarios)

    oficinas = [
        ("Letramento Digital e Cidadania na Terceira Idade", "Adultos e Idosos (50+)", "Bruno Cardoso De Oliveira Souza", "Terças e Quintas, 14h às 16h", 15, 30, "Concluída"),
        ("Tecnologia, Produtividade e Currículo Digital", "Jovens em Busca de Emprego (16 a 29)", "Bruno Cardoso De Oliveira Souza", "Terças e Quintas, 18h30 às 20h30", 15, 30, "Concluída"),
        ("Introdução à Lógica de Programação e Web", "Jovens e Adolescentes", "Bruno Cardoso De Oliveira Souza", "Sábados, 09h às 12h", 12, 24, "Planejada")
    ]
    cursor.executemany("""
    INSERT INTO oficinas (titulo, publico_alvo, instrutor, dias_horario, vagas, carga_horaria, status)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, oficinas)

    matriculas = [
        (1, 1, 95.0, "Concluído"),
        (2, 2, 100.0, "Concluído"),
        (3, 1, 90.0, "Concluído"),
        (4, 2, 95.0, "Concluído"),
        (5, 2, 100.0, "Concluído"),
        (6, 1, 85.0, "Concluído"),
        (7, 2, 90.0, "Concluído"),
        (8, 1, 95.0, "Concluído")
    ]
    cursor.executemany("""
    INSERT INTO matriculas (beneficiario_id, oficina_id, frequencia_percentual, status)
    VALUES (?, ?, ?, ?)
    """, matriculas)

    doacoes = [
        ("Cestas Básicas de Alimentos", "Alimentos", 85, "unidades", "Mesa Brasil SESC / Doadores Locais", "Disponível"),
        ("Kits de Higiene Pessoal", "Higiene", 60, "kits", "Campanha do Agasalho e Saúde", "Disponível"),
        ("Computadores Desktop Recondicionados", "Equipamentos", 12, "unidades", "Empresa Parceira de Tecnologia", "Em Uso no Telecentro"),
        ("Leite Integral em Pó", "Alimentos", 120, "latas", "Cooperativa de Laticínios", "Disponível"),
        ("Kits de Material Escolar", "Educação", 50, "kits", "Voluntários do Bairro", "Disponível")
    ]
    cursor.executemany("""
    INSERT INTO doacoes (item, categoria, quantidade, unidade, doador, status_estoque)
    VALUES (?, ?, ?, ?, ?, ?)
    """, doacoes)

if __name__ == "__main__":
    init_db()
    print("Banco de dados sgcom.db inicializado e semeado com sucesso!")

