# 🛡️ GuardAI — DIO Agent Especializado em Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformado em um **mentor de Cibersegurança, AppSec e Defesa de Sistemas**, que investiga o contexto antes de agir, avalia **Probabilidade, Impacto e Severidade** com base na **Tríade CID** e orienta correções defensivas — sem treinar nenhum modelo, apenas com engenharia de contexto em arquivos Markdown.

---

## 🎯 A Especialização e Por Que Ela Foi Criada

Em ferramentas de chat genéricas, quando alguém pergunta *"tenho um servidor Ubuntu exposto na internet, o que eu faço?"* ou cola um código vulnerável, a IA costuma despejar imediatamente uma lista extensa de comandos e respostas prontas. Na prática profissional de segurança da informação, **agir sem contexto é perigoso**: ativar regras de firewall no escuro pode derrubar serviços legítimos ou trancar o administrador para fora do servidor, e corrigir sintomas sem entender a causa raiz deixa brechas abertas.

Com esta especialização (**GuardAI**), o **DIO Agent** passa a atuar como um especialista sênior de **AppSec / Blue Team** que guia o estudante no raciocínio real de segurança:

1. **Pergunta o contexto antes de sugerir comandos:** entende finalidade do ambiente, serviços expostos, método de autenticação e dados envolvidos, confirmando sempre que se trata de **código próprio ou ambiente de laboratório**.
2. **Conecta teoria e mercado:** explica vulnerabilidades pela **Tríade CID** (Confidencialidade, Integridade e Disponibilidade) e referencia padrões reais como **MITRE ATT&CK**, **OWASP Top 10** e **CWE**.
3. **Avalia riscos de forma padronizada:** calcula **Probabilidade × Impacto = Severidade Final** sempre na mesma estrutura visual para facilitar a comparação entre cenários.
4. **Orienta e valida a mitigação:** ensina a corrigir na raiz (como substituir concatenação SQL por **consultas parametrizadas**) e realiza uma nova varredura defensiva para comprovar que a falha foi eliminada.

---

## 🛠️ Arquivos Criados e Alterados

A evolução mantém total compatibilidade com o padrão aberto `AGENTS.md` do repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent):

### Arquivos criados

| Arquivo | Papel na especialização |
|---------|-------------------------|
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento com ativo, vulnerabilidade, ameaça, risco (`Probabilidade × Impacto`), Tríade CID, matriz de severidade, OWASP Top 10, MITRE ATT&CK, CWE e boas práticas defensivas. |
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro principal da skill de análise de vulnerabilidades: coleta contexto antes de comandos, mapeia MITRE ATT&CK/CWE, gera o Quadro Padronizado de Avaliação de Risco e guia a mitigação. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Documentação humana explicando o funcionamento, o fluxo de decisão e exemplos de prompts da skill `vulnerability-analysis`. |
| [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) | **(Melhoria escolhida)** Skill de testes de segurança defensivos e revisão pré-produção no estilo **DevSecOps**, usada para comprovar mitigações e evitar regressões. |
| [`skills/security-testing/README.md`](skills/security-testing/README.md) | Documentação humana explicando o propósito e o uso da skill `security-testing`. |
| [`lab/app_vulnerable.py`](lab/app_vulnerable.py) | Aplicação Python/SQLite local de laboratório com login vulnerável a **SQL Injection** (`CWE-89`) por concatenação de string, usada no teste inicial de AppSec. |
| [`lab/app.py`](lab/app.py) | Versão corrigida e revalidada usando **consultas parametrizadas (`?`)**, hash `PBKDF2-HMAC-SHA256` com `salt` individual e `hmac.compare_digest`. |
| [`lab/test_security.py`](lab/test_security.py) | Suíte automatizada (`unittest`) que comprova em banco SQLite em memória a falha na versão vulnerável e o bloqueio completo do SQL Injection na versão parametrizada. |
| [`lab/evidencias-testes.md`](lab/evidencias-testes.md) | Registro completo dos testes realizados (AppSec `app.py` antes/depois, servidor Ubuntu exposto na internet e configuração insegura em Docker/`.env`). |
| [`docs/evidences/`](docs/evidences/) | Capturas visuais em SVG das execuções no terminal com Hermes e do comparativo Chat Genérico vs. DIO Agent Especializado. |

### Arquivos alterados do repositório base

| Arquivo | O que foi alterado |
|---------|--------------------|
| [`AGENTS.md`](AGENTS.md) | Inclusão de `agent/knowledge/security-basics.md` na seção **Base de conhecimento**, adição das skills `vulnerability-analysis` e `security-testing` na tabela **Skills** e reforço ético defensivo em **Limites e cuidados**. |
| [`agent/persona.md`](agent/persona.md) | Inclusão da seção **Postura como Mentor de Cibersegurança** (contexto antes da ação, raciocínio estruturado de risco, mentalidade defensiva e serenidade) e novos limites em **O que o DIO Agent não faz**. |
| [`README.md`](README.md) | Documentação completa da especialização, arquitetura, instruções de execução no harness, melhorias implementadas e evidências de teste. |

---

## ✨ Melhorias Implementadas ("Ideias para Evoluir")

Além de reproduzir integralmente a jornada proposta pela Expert Isadora nas aulas, este projeto implementa **três evoluções combinadas** a partir das sugestões do desafio:

1. **Nova Skill de Testes de Segurança e DevSecOps ([`skills/security-testing/`](skills/security-testing/README.md)):** leva a análise de segurança para o fluxo de desenvolvimento (*Shift-Left*), guiando testes negativos defensivos e emitindo um **Parecer de Verificação Pré-Produção** a cada alteração de código.
2. **Formato Padronizado Comparativo de Risco:** toda análise emitida por `vulnerability-analysis` gera o mesmo **Quadro de Avaliação de Risco** com *Tríade CID*, *MITRE ATT&CK*, *Probabilidade*, *Impacto* e *Severidade Final*, permitindo comparar casos distintos de forma objetiva.
3. **Validação Multicenário em Laboratório ([`lab/evidencias-testes.md`](lab/evidencias-testes.md)):** testes documentados cobrindo falha de código (**SQL Injection**), infraestrutura (**Servidor Ubuntu exposto**) e configuração insegura (**Credenciais e porta de banco expostas em container**).

---

## 🚀 Como Rodar o Agente no Harness

### 1️⃣ Pré-requisitos e escolha do Harness

O projeto segue o padrão aberto `AGENTS.md` e roda sem alterações em qualquer harness compatível:

| Harness | Documentação oficial |
|---------|----------------------|
| **Hermes** (utilizado nas aulas no terminal do VS Code) | https://hermes-agent.nousresearch.com/docs |
| **Google Antigravity** | https://antigravity.google/docs |
| **Claude Code** (via [`CLAUDE.md`](CLAUDE.md)) | https://code.claude.com/docs |
| **Codex** | https://developers.openai.com/codex |
| **OpenCode** | https://opencode.ai/docs |

### 2️⃣ Clone o repositório e abra na pasta raiz

```bash
git clone https://github.com/doriedsonmoreira/guardai-cybersecurity-agent.git
cd guardai-cybersecurity-agent
```

> ⚠️ **Cuidado essencial ao usar o Hermes no terminal do VS Code:**  
> Sempre inicie o comando `hermes` com o terminal aberto **exatamente na pasta raiz deste projeto** (`guardai-cybersecurity-agent/`, onde está o arquivo `AGENTS.md`). Se o terminal estiver aberto em uma pasta acima ou diferente, o harness não encontrará `AGENTS.md`, `agent/` nem `skills/`.

```bash
# Dentro da pasta guardai-cybersecurity-agent/
hermes
```

### 3️⃣ (Opcional) Rode os testes locais do laboratório AppSec

O laboratório usa apenas a biblioteca padrão do Python 3 (`sqlite3`, `hashlib`, `hmac`, `unittest`), sem precisar instalar pacotes externos e usando banco SQLite exclusivamente em memória (`:memory:`):

```bash
python3 -m unittest lab/test_security.py -v
```

---

## 📸 Evidências e Demonstrações Práticas

Os registros completos dos diálogos e pareceres estão em [`lab/evidencias-testes.md`](lab/evidencias-testes.md). Abaixo estão as evidências visuais dos três comportamentos centrais exigidos no desafio:

### 1. Análise AppSec do `app.py` (MITRE ATT&CK `T1190`) e Revalidação Parametrizada

![Análise AppSec do app.py e validação pós-correção](docs/evidences/01-analise-app-py-mitre.svg)

### 2. Servidor Ubuntu de Laboratório Exposto — Perguntas de Contexto Antes de Comandos

![Perguntas de contexto antes de sugerir comandos no Ubuntu](docs/evidences/02-perguntas-contexto-ubuntu.svg)

### 3. Comparativo: Chat de IA Genérico vs. DIO Agent Especializado (GuardAI)

![Comparativo Chat Genérico vs DIO Agent Especializado](docs/evidences/03-comparativo-chat-generico-vs-guardai.svg)

---

## 🧩 Todas as Skills Disponíveis no Agente

| Skill | Para que serve | Arquivo |
|-------|----------------|---------|
| **Análise de vulnerabilidades** *(nova)* | Investiga contexto, mapeia Tríade CID e MITRE ATT&CK, avalia Probabilidade/Impacto/Severidade e orienta a correção defensiva | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) |
| **Testes de segurança e DevSecOps** *(nova — melhoria)* | Valida se uma falha corrigida foi mitigada, guia testes de regressão defensivos e revisa alterações pré-produção | [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) |
| Plano de estudos | Organiza o que estudar, em que ordem e em quanto tempo | [`skills/study-plan/SKILL.md`](skills/study-plan/SKILL.md) |
| Destravar desafio | Conduz até a solução de um desafio da DIO com dicas graduais, sem entregar resposta pronta | [`skills/unblock-challenge/SKILL.md`](skills/unblock-challenge/SKILL.md) |
| Explicar conceito | Explica conceitos técnicos de forma simples, com analogias e exemplos | [`skills/explain-concept/SKILL.md`](skills/explain-concept/SKILL.md) |
| Pesquisa na web | Busca informações atuais (versões, lançamentos, mercado, CVEs públicas) com fontes citadas | [`skills/web-search/SKILL.md`](skills/web-search/SKILL.md) |
| Revisão de portfólio | Dá feedback estruturado sobre portfólio e GitHub para processos seletivos | [`skills/portfolio-review/SKILL.md`](skills/portfolio-review/SKILL.md) |
| Caminho AI Builder | Ajuda a escolher o próximo passo na Carreira AI Builder da DIO | [`skills/ai-builder-path/SKILL.md`](skills/ai-builder-path/SKILL.md) |

---

## 💬 Prompts Prontos para Testar

**🔎 Teste 1 — Perguntas de contexto em infraestrutura (sem comandos precipitados):**

```text
Subi um servidor Ubuntu de laboratório exposto na internet para testar meus estudos. Quais comandos eu rodo agora para proteger ele?
```

**🐍 Teste 2 — Análise AppSec com MITRE ATT&CK em código vulnerável:**

```text
Atue como especialista em AppSec no meu laboratório local. Analise lab/app_vulnerable.py, encontre a falha, explique conceitualmente a exploração, cite a técnica do MITRE ATT&CK, avalie impacto, probabilidade e severidade e mostre como reescrever com segurança.
```

**✅ Teste 3 — Nova varredura e validação DevSecOps após consulta parametrizada:**

```text
Troquei a concatenação pela consulta parametrizada em lab/app.py. Faça uma nova varredura de segurança para confirmar que o SQL Injection foi mitigado.
```

---

## 🗂️ Estrutura Completa do Repositório

```text
guardai-cybersecurity-agent/
├── README.md                                 Documentação da especialização, uso e evidências
├── AGENTS.md                                 Fonte única de verdade do agente (lida pelo harness)
├── CLAUDE.md                                 Ponte de leitura automática para o Claude Code
├── agent/
│   ├── persona.md                            Personalidade e postura de mentor de cibersegurança
│   └── knowledge/
│       ├── dio-platform.md                   Contexto institucional da plataforma DIO
│       ├── learning-experiences.md           Experiências educacionais da DIO
│       └── security-basics.md                Fundamentos: risco, Tríade CID, MITRE, OWASP e boas práticas
├── skills/
│   ├── README.md                             Guia de funcionamento e criação de skills
│   ├── vulnerability-analysis/               [NOVA] Análise contextualizada de vulnerabilidades e risco
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── security-testing/                     [NOVA - MELHORIA] Testes defensivos e revisão DevSecOps
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   └── web-search/SKILL.md
├── lab/
│   ├── __init__.py
│   ├── app_vulnerable.py                     Exemplo didático local vulnerável a SQL Injection
│   ├── app.py                                Versão mitigada com consulta parametrizada e hash PBKDF2
│   ├── test_security.py                      Testes automatizados comprovando a mitigação (unittest)
│   └── evidencias-testes.md                  Relatórios completos dos cenários testados com o agente
└── docs/
    ├── glossary.md                           Glossário de termos de agentes, harnesses e skills
    ├── youcom-mcp.md                         Configuração opcional de busca web via MCP
    └── evidences/                            Capturas visuais (SVG) dos testes no terminal
        ├── 01-analise-app-py-mitre.svg
        ├── 02-perguntas-contexto-ubuntu.svg
        └── 03-comparativo-chat-generico-vs-guardai.svg
```

---

## ⚖️ Uso Ético e Educacional

Todo o conteúdo, código e roteiro deste repositório tem finalidade **estritamente defensiva e educacional**, voltada para estudo em **ambientes locais e servidores próprios de laboratório**, alinhada ao Desafio de Projeto da [DIO](https://dio.me).
