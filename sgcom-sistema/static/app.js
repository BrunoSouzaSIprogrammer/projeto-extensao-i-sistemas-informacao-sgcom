/**
 * app.js - Lógica Front-end do SGCom
 * Sistema de Gestão Comunitária - Projeto de Extensão I
 */

document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    carregarStatus();
    carregarBeneficiarios();
    carregarOficinas();
    carregarDoacoes();
});

// Navegação por abas
function initNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    const tabContents = document.querySelectorAll('.tab-content');
    const pageTitle = document.getElementById('page-title');
    const pageSubtitle = document.getElementById('page-subtitle');

    const titulosPorAba = {
        'tab-dashboard': {
            titulo: 'Painel de Controle & Metas Globais',
            subtitulo: 'Acompanhamento de impacto socioeconômico e alinhamento com a Agenda 2030 da ONU'
        },
        'tab-beneficiarios': {
            titulo: 'Famílias & Beneficiários Assistidos',
            subtitulo: 'Registro individualizado, análise de vulnerabilidade e histórico de atendimentos'
        },
        'tab-oficinas': {
            titulo: 'Oficinas de Inclusão Digital',
            subtitulo: 'Capacitação prática em tecnologia para jovens, adultos e melhor idade'
        },
        'tab-doacoes': {
            titulo: 'Gestão de Donativos & Estoque Solidário',
            subtitulo: 'Rastreabilidade de entradas e saídas de cestas básicas e materiais'
        },
        'tab-academico': {
            titulo: 'Portfólio Acadêmico & Ciclo PDCA',
            subtitulo: 'Evidências do Projeto de Extensão I - Bacharelado em Sistemas de Informação'
        }
    };

    navItems.forEach(btn => {
        btn.addEventListener('click', () => {
            navItems.forEach(b => b.classList.remove('active'));
            tabContents.forEach(t => t.classList.remove('active'));

            btn.classList.add('active');
            const targetId = btn.getAttribute('data-tab');
            const targetContent = document.getElementById(targetId);
            if (targetContent) targetContent.classList.add('active');

            if (titulosPorAba[targetId]) {
                pageTitle.innerText = titulosPorAba[targetId].titulo;
                pageSubtitle.innerText = titulosPorAba[targetId].subtitulo;
            }
        });
    });
}

// Carregar Status
async function carregarStatus() {
    try {
        const res = await fetch('/api/status');
        if (res.ok) {
            const data = await res.json();
            const est = data.estatisticas;
            if (est) {
                document.getElementById('stat-beneficiarios').innerText = est.total_beneficiarios;
                document.getElementById('stat-capacitados').innerText = est.total_capacitados;
                document.getElementById('stat-doacoes').innerText = est.total_itens_estoque;
            }
        }
    } catch (e) {
        console.warn('Rodando em modo estático / offline:', e);
    }
}

// Carregar Beneficiários
let todosBeneficiarios = [];

async function carregarBeneficiarios(search = '') {
    try {
        const url = search ? `/api/beneficiarios?search=${encodeURIComponent(search)}` : '/api/beneficiarios';
        const res = await fetch(url);
        if (res.ok) {
            todosBeneficiarios = await res.json();
            renderBeneficiarios(todosBeneficiarios);
        }
    } catch (e) {
        console.warn('Erro ao carregar beneficiários:', e);
    }
}

function renderBeneficiarios(lista) {
    const tbody = document.getElementById('tabela-beneficiarios-body');
    if (!tbody) return;
    tbody.innerHTML = '';

    if (lista.length === 0) {
        tbody.innerHTML = '<tr><td colspan="8" style="text-align:center; padding: 20px; color:#94a3b8;">Nenhum beneficiário encontrado.</td></tr>';
        return;
    }

    lista.forEach(b => {
        const tr = document.createElement('tr');
        const rendaFormatada = Number(b.renda_familiar || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
        tr.innerHTML = `
            <td>#${b.id}</td>
            <td><strong>${b.nome}</strong></td>
            <td>${b.cpf}</td>
            <td>${b.telefone || 'Não informado'}</td>
            <td>${b.bairro || 'Esperança'}</td>
            <td>${rendaFormatada}</td>
            <td><span class="tag-vuln ${b.vulnerabilidade}">${b.vulnerabilidade}</span></td>
            <td>
                <button class="btn btn-outline" style="padding: 4px 8px; font-size: 0.75rem;" onclick="detalharBeneficiario(${b.id})">Visualizar</button>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

function filtrarBeneficiarios() {
    const termo = document.getElementById('input-search-beneficiario').value.toLowerCase();
    const filtrados = todosBeneficiarios.filter(b => 
        b.nome.toLowerCase().includes(termo) || 
        b.cpf.toLowerCase().includes(termo) || 
        (b.bairro && b.bairro.toLowerCase().includes(termo))
    );
    renderBeneficiarios(filtrados);
}

// Carregar Oficinas
async function carregarOficinas() {
    try {
        const res = await fetch('/api/oficinas');
        if (res.ok) {
            const oficinas = await res.json();
            const grid = document.getElementById('grid-oficinas');
            if (!grid) return;
            grid.innerHTML = '';

            oficinas.forEach(o => {
                const card = document.createElement('div');
                card.className = 'oficina-card';
                card.innerHTML = `
                    <div class="oficina-header">
                        <span class="oficina-status">${o.status}</span>
                        <small style="color:#64748b;">${o.carga_horaria} horas</small>
                    </div>
                    <h4>${o.titulo}</h4>
                    <p class="oficina-detail"><strong>Público:</strong> ${o.publico_alvo}</p>
                    <p class="oficina-detail"><strong>Instrutor:</strong> ${o.instrutor}</p>
                    <p class="oficina-detail"><strong>Horário:</strong> ${o.dias_horario}</p>
                    <div style="margin-top: 14px; padding-top: 10px; border-top: 1px solid #f1f5f9; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-size: 0.8rem; color:#475569;">Vagas: <strong>${o.vagas}</strong></span>
                        <span style="font-size: 0.8rem; color:#16a34a; font-weight:600;">Turma Concluída</span>
                    </div>
                `;
                grid.appendChild(card);
            });
        }
    } catch (e) {
        console.warn('Erro ao carregar oficinas:', e);
    }
}

// Carregar Doações
async function carregarDoacoes() {
    try {
        const res = await fetch('/api/doacoes');
        if (res.ok) {
            const doacoes = await res.json();
            const tbody = document.getElementById('tabela-doacoes-body');
            if (!tbody) return;
            tbody.innerHTML = '';

            doacoes.forEach(d => {
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td>#${d.id}</td>
                    <td><strong>${d.item}</strong></td>
                    <td><span style="background:#f1f5f9; padding: 2px 8px; border-radius:4px; font-size:0.8rem;">${d.categoria}</span></td>
                    <td><strong>${d.quantidade}</strong></td>
                    <td>${d.unidade}</td>
                    <td>${d.doador || 'Comunidade'}</td>
                    <td><span style="color: #16a34a; font-weight: 600;">${d.status_estoque}</span></td>
                `;
                tbody.appendChild(tr);
            });
        }
    } catch (e) {
        console.warn('Erro ao carregar doações:', e);
    }
}

// Modais
function abrirModalBeneficiario() {
    document.getElementById('modal-beneficiario').classList.add('active');
}

function abrirModalOficina() {
    alert('Funcionalidade disponível para administradores.');
}

function abrirModalDoacao() {
    document.getElementById('modal-doacao').classList.add('active');
}

function fecharModais() {
    document.querySelectorAll('.modal').forEach(m => m.classList.remove('active'));
}

async function salvarBeneficiario(e) {
    e.preventDefault();
    const dados = {
        nome: document.getElementById('b-nome').value,
        cpf: document.getElementById('b-cpf').value,
        telefone: document.getElementById('b-telefone').value,
        endereco: document.getElementById('b-endereco').value,
        bairro: document.getElementById('b-bairro').value,
        renda_familiar: document.getElementById('b-renda').value,
        membros_familia: document.getElementById('b-membros').value,
        vulnerabilidade: document.getElementById('b-vulnerabilidade').value
    };

    try {
        const res = await fetch('/api/beneficiarios', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(dados)
        });

        if (res.ok) {
            alert('Família / Beneficiário cadastrado com sucesso!');
            fecharModais();
            document.getElementById('form-beneficiario').reset();
            carregarBeneficiarios();
            carregarStatus();
        } else {
            const err = await res.json();
            alert('Erro: ' + (err.error || 'Falha ao cadastrar'));
        }
    } catch (err) {
        alert('Erro ao comunicar com o servidor: ' + err);
    }
}

async function salvarDoacao(e) {
    e.preventDefault();
    const dados = {
        item: document.getElementById('d-item').value,
        categoria: document.getElementById('d-categoria').value,
        quantidade: document.getElementById('d-quantidade').value,
        unidade: document.getElementById('d-unidade').value,
        doador: document.getElementById('d-doador').value
    };

    try {
        const res = await fetch('/api/doacoes', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(dados)
        });

        if (res.ok) {
            alert('Doação registrada com sucesso no estoque!');
            fecharModais();
            document.getElementById('form-doacao').reset();
            carregarDoacoes();
            carregarStatus();
        }
    } catch (err) {
        alert('Erro ao registrar doação: ' + err);
    }
}

function detalharBeneficiario(id) {
    const b = todosBeneficiarios.find(x => x.id === id);
    if (b) {
        alert(`Ficha Social do Beneficiário:\n\nNome: ${b.nome}\nCPF: ${b.cpf}\nTelefone: ${b.telefone}\nEndereço: ${b.endereco} - ${b.bairro}\nRenda Familiar: R$ ${b.renda_familiar}\nMembros na Família: ${b.membros_familia}\nGrau de Vulnerabilidade: ${b.vulnerabilidade}`);
    }
}

