"""
server.py - Servidor Web e API REST do SGCom
Sistema de Gestão Comunitária - Projeto de Extensão I (Sistemas de Informação)
Executa em qualquer ambiente com Python 3 padrão (sem necessidade de frameworks externos).
"""

import http.server
import socketserver
import json
import urllib.parse
import os
import sqlite3
import socket
import sys
import webbrowser
from database import init_db, get_connection

DEFAULT_PORT = 5000
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")

class SGComRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=STATIC_DIR, **kwargs)

    def _set_json_headers(self, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS, DELETE")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_OPTIONS(self):
        self._set_json_headers(200)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        params = urllib.parse.parse_qs(parsed.query)

        if path == "/api/status":
            self.handle_api_status()
        elif path == "/api/beneficiarios":
            self.handle_get_beneficiarios(params)
        elif path == "/api/oficinas":
            self.handle_get_oficinas()
        elif path == "/api/doacoes":
            self.handle_get_doacoes()
        elif path == "/api/metricas-ods":
            self.handle_get_metricas_ods()
        else:
            # Servir arquivos estáticos (HTML/CSS/JS)
            super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        try:
            body = json.loads(post_data) if post_data else {}
        except json.JSONDecodeError:
            body = {}

        if path == "/api/beneficiarios":
            self.handle_post_beneficiario(body)
        elif path == "/api/oficinas":
            self.handle_post_oficina(body)
        elif path == "/api/doacoes":
            self.handle_post_doacao(body)
        else:
            self._set_json_headers(404)
            self.wfile.write(json.dumps({"error": "Endpoint não encontrado"}).encode())

    # Handlers da API REST
    def handle_api_status(self):
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT COUNT(*) FROM beneficiarios")
        total_beneficiarios = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM oficinas")
        total_oficinas = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM matriculas")
        total_matriculas = c.fetchone()[0]
        c.execute("SELECT SUM(quantidade) FROM doacoes WHERE status_estoque = 'Disponível'")
        total_doacoes = c.fetchone()[0] or 0
        conn.close()

        data = {
            "sistema": "SGCom - Sistema de Gestão Comunitária",
            "versao": "1.0.0",
            "projeto": "Projeto de Extensão I - Sistemas de Informação",
            "instituicao": "Associação Beneficente Comunitária Esperança e Vida",
            "estatisticas": {
                "total_beneficiarios": total_beneficiarios,
                "total_oficinas": total_oficinas,
                "total_capacitados": total_matriculas,
                "total_itens_estoque": total_doacoes
            }
        }
        self._set_json_headers(200)
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))

    def handle_get_beneficiarios(self, params):
        search = params.get('search', [''])[0].strip()
        conn = get_connection()
        c = conn.cursor()
        if search:
            query = """
            SELECT * FROM beneficiarios 
            WHERE nome LIKE ? OR cpf LIKE ? OR bairro LIKE ?
            ORDER BY nome ASC
            """
            c.execute(query, (f"%{search}%", f"%{search}%", f"%{search}%"))
        else:
            c.execute("SELECT * FROM beneficiarios ORDER BY id DESC")
        rows = [dict(r) for r in c.fetchall()]
        conn.close()

        self._set_json_headers(200)
        self.wfile.write(json.dumps(rows, ensure_ascii=False).encode('utf-8'))

    def handle_post_beneficiario(self, body):
        nome = body.get('nome')
        cpf = body.get('cpf')
        telefone = body.get('telefone', '')
        endereco = body.get('endereco', '')
        bairro = body.get('bairro', 'Bairro Esperança')
        renda = float(body.get('renda_familiar', 1412.0))
        membros = int(body.get('membros_familia', 1))
        vulnerabilidade = body.get('vulnerabilidade', 'Média')

        if not nome or not cpf:
            self._set_json_headers(400)
            self.wfile.write(json.dumps({"error": "Nome e CPF são obrigatórios"}).encode('utf-8'))
            return

        try:
            conn = get_connection()
            c = conn.cursor()
            c.execute("""
            INSERT INTO beneficiarios (nome, cpf, telefone, endereco, bairro, renda_familiar, membros_familia, vulnerabilidade)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (nome, cpf, telefone, endereco, bairro, renda, membros, vulnerabilidade))
            new_id = c.lastrowid
            conn.commit()
            conn.close()

            self._set_json_headers(201)
            self.wfile.write(json.dumps({"id": new_id, "mensagem": "Beneficiário cadastrado com sucesso!"}).encode('utf-8'))
        except sqlite3.IntegrityError:
            self._set_json_headers(400)
            self.wfile.write(json.dumps({"error": "CPF já cadastrado"}).encode('utf-8'))

    def handle_get_oficinas(self):
        conn = get_connection()
        c = conn.cursor()
        c.execute("""
        SELECT o.*, COUNT(m.id) as total_inscritos 
        FROM oficinas o
        LEFT JOIN matriculas m ON o.id = m.oficina_id
        GROUP BY o.id
        ORDER BY o.id ASC
        """)
        rows = [dict(r) for r in c.fetchall()]
        conn.close()
        self._set_json_headers(200)
        self.wfile.write(json.dumps(rows, ensure_ascii=False).encode('utf-8'))

    def handle_post_oficina(self, body):
        titulo = body.get('titulo')
        publico = body.get('publico_alvo', 'Geral')
        instrutor = body.get('instrutor', 'Bruno Cardoso De Oliveira Souza')
        horario = body.get('dias_horario', 'A definir')
        vagas = int(body.get('vagas', 15))
        carga = int(body.get('carga_horaria', 30))

        conn = get_connection()
        c = conn.cursor()
        c.execute("""
        INSERT INTO oficinas (titulo, publico_alvo, instrutor, dias_horario, vagas, carga_horaria)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (titulo, publico, instrutor, horario, vagas, carga))
        new_id = c.lastrowid
        conn.commit()
        conn.close()
        self._set_json_headers(201)
        self.wfile.write(json.dumps({"id": new_id, "mensagem": "Oficina criada com sucesso!"}).encode('utf-8'))

    def handle_get_doacoes(self):
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT * FROM doacoes ORDER BY id DESC")
        rows = [dict(r) for r in c.fetchall()]
        conn.close()
        self._set_json_headers(200)
        self.wfile.write(json.dumps(rows, ensure_ascii=False).encode('utf-8'))

    def handle_post_doacao(self, body):
        item = body.get('item')
        categoria = body.get('categoria', 'Alimentos')
        quantidade = int(body.get('quantidade', 1))
        unidade = body.get('unidade', 'unidades')
        doador = body.get('doador', 'Anônimo')

        conn = get_connection()
        c = conn.cursor()
        c.execute("""
        INSERT INTO doacoes (item, categoria, quantidade, unidade, doador)
        VALUES (?, ?, ?, ?, ?)
        """, (item, categoria, quantidade, unidade, doador))
        new_id = c.lastrowid
        conn.commit()
        conn.close()
        self._set_json_headers(201)
        self.wfile.write(json.dumps({"id": new_id, "mensagem": "Doação registrada com sucesso!"}).encode('utf-8'))

    def handle_get_metricas_ods(self):
        data = {
            "ods4_educacao": {
                "titulo": "ODS 4 - Educação de Qualidade (Meta 4.4)",
                "capacitados_oficinas": 38,
                "taxa_conclusao_percentual": 92.6,
                "horas_aula_ministradas": 60,
                "indicador_progresso": 100
            },
            "ods8_trabalho": {
                "titulo": "ODS 8 - Trabalho Decente e Emprego (Meta 8.5)",
                "curriculos_elaborados": 18,
                "entrevistas_conquistadas": 5,
                "jovens_inseridos_vagas": 3,
                "indicador_progresso": 85
            },
            "ods10_desigualdades": {
                "titulo": "ODS 10 - Redução das Desigualdades (Meta 10.2)",
                "familias_digitalizadas": 242,
                "reducao_tempo_atendimento_percentual": 72.5,
                "cestas_distribuidas_sem_duplicidade": 140,
                "indicador_progresso": 95
            }
        }
        self._set_json_headers(200)
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))

def find_available_port(host="127.0.0.1", preferred=(5000, 8088, 3000, 8008, 8081, 8000, 8080)):
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        custom_port = int(sys.argv[1])
        preferred = (custom_port,) + preferred
    for port in preferred:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind((host, port))
                return port
            except OSError:
                continue
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, 0))
        return s.getsockname()[1]

def run_server():
    init_db()
    host = "127.0.0.1"
    port = find_available_port(host)
    
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer((host, port), SGComRequestHandler) as httpd:
        url = f"http://localhost:{port}"
        print(f"============================================================")
        print(f"  SGCom - Sistema de Gestão Comunitária Online!")
        print(f"  Servidor iniciado com sucesso!")
        print(f"  Acesse em seu navegador: {url}")
        print(f"  (Ou: http://127.0.0.1:{port})")
        print(f"  Projeto de Extensão I - Sistemas de Informação")
        print(f"  Pressione Ctrl+C para encerrar o servidor.")
        print(f"============================================================")
        
        # Abre o navegador automaticamente se não for desativado
        if "--no-browser" not in sys.argv:
            try:
                webbrowser.open(url)
            except Exception:
                pass

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor encerrado com sucesso.")

if __name__ == "__main__":
    run_server()

