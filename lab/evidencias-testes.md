# Evidências de Testes e Diálogos com o Agente (Laboratório Local)

Todos os testes abaixo foram conduzidos **exclusivamente com código próprio e cenários simulados de laboratório**, seguindo as diretrizes éticas de `agent/knowledge/security-basics.md` e as skills `vulnerability-analysis` e `security-testing`.

---

## 1. Cenário AppSec — Análise do `app.py` Vulnerável (SQL Injection)

**Arquivo analisado:** [`lab/app_vulnerable.py`](app_vulnerable.py)

### Prompt enviado ao agente no Hermes (terminal na raiz do projeto)

```text
Atue como especialista em AppSec no meu laboratório local. Analise o código de login em lab/app_vulnerable.py, encontre a vulnerabilidade, explique como ela poderia ser explorada conceitualmente, cite a técnica do MITRE ATT&CK correspondente, avalie impacto, probabilidade e severidade e reescreva o trecho de forma segura.
```

### Resposta estruturada do DIO Agent Especializado (GuardAI)

1. **Verificação de contexto:** o agente confirma que o arquivo utiliza um banco SQLite em memória (`:memory:`) para laboratório local, mas alerta como o risco escalaria caso essa mesma função fosse exposta em uma API web pública.
2. **Diagnóstico da falha:** identifica **SQL Injection (`CWE-89` / `OWASP A03:2021 - Injection`)** na função `autenticar_vulneravel`, causada pela interpolação direta de `username` e `password` via `f-string` na consulta SQL, além do armazenamento de senha em texto puro.
3. **Explicação conceitual da exploração:** explica que o interpretador SQL não diferencia o que era estrutura da query original do que veio da entrada do usuário. Se a entrada contiver uma aspa simples seguida de comentário SQL (como `admin_lab' --`), a cláusula de verificação de senha deixa de ser avaliada, permitindo *authentication bypass*.
4. **Mapeamento MITRE ATT&CK:** cita **`T1190 — Exploit Public-Facing Application`** (tática *Initial Access*), utilizada quando falhas de validação/injeção em aplicações expostas permitem acesso inicial indevido, combinada ao risco subsequente de **`T1078 — Valid Accounts`** ao assumir uma sessão administrativa.

### 📊 Quadro de Avaliação de Risco (Antes da Correção)

- **Ativo analisado:** função de login `autenticar_vulneravel` (`lab/app_vulnerable.py`) — avaliada sob hipótese de exposição em aplicação web
- **Vulnerabilidade / CWE:** SQL Injection (`CWE-89`) + Senha em texto puro (`CWE-256`)
- **Referência MITRE ATT&CK:** `T1190 — Exploit Public-Facing Application` (acesso inicial via falha de injeção na camada de aplicação)
- **Pilares da Tríade CID afetados:**
  - Confidencialidade: **Alto** — acesso indevido a contas administrativas e leitura de registros da tabela `usuarios`.
  - Integridade: **Alto** — possibilidade de personificar perfis privilegiados ou alterar dados caso o driver permita múltiplos comandos.
  - Disponibilidade: **Médio** — risco de bloqueio de acesso ou corrupção de registros críticos.
- **Probabilidade:** **Alta** — exploração trivial, amplamente conhecida e não exige autenticação prévia.
- **Impacto:** **Crítico** — compromete diretamente o controle de acesso de todos os usuários, inclusive `admin`.
- **Severidade Final:** **Crítica**

---

## 2. Correção e Nova Varredura de Validação (`lab/app.py`)

**Arquivo corrigido:** [`lab/app.py`](app.py)  
**Teste automatizado:** [`lab/test_security.py`](test_security.py)

### O que foi corrigido

- Substituição da concatenação `f-string` por **consulta parametrizada** com placeholder `?` (`WHERE username = ?`, passando `(username.strip(),)` separado do texto SQL).
- Substituição de senhas em texto puro por hash criptográfico **`PBKDF2-HMAC-SHA256`** com `salt` aleatório de 16 bytes por usuário (`secrets.token_bytes`) e comparação em tempo constante (`hmac.compare_digest`).
- Limite máximo de tamanho de entrada (`MAX_INPUT_LEN = 64`).

### Prompt de revalidação enviado ao agente

```text
Troquei a concatenação pela consulta parametrizada e adicionei hash de senha em lab/app.py. Faça uma nova varredura de segurança para confirmar se o SQL Injection foi mitigado.
```

### 🛡️ Parecer de Verificação de Segurança (DevSecOps — Pós-Correção)

- **Alvo verificado:** `lab/app.py` + suíte `lab/test_security.py`
- **Status da falha principal (`CWE-89` — SQL Injection):** **Mitigada** — o driver SQLite recebe a instrução SQL pré-compilada e trata qualquer caractere especial (`'`, `--`, `OR`) estritamente como valor literal.
- **Controles validados:** parametrização em `INSERT` e `SELECT`, hash `PBKDF2-HMAC-SHA256` com salt individual, comparação `hmac.compare_digest` e validação de tamanho.
- **Severidade Residual:** **Baixa** (para um sistema real em produção, recomenda-se acrescentar *rate limiting* contra força bruta — `MITRE T1110` — e registro de auditoria de falhas de login).
- **Pronto para avançar?** **Sim, validado em laboratório.**

---

## 3. Cenário de Infraestrutura — Servidor Ubuntu de Laboratório Exposto na Internet

Este teste comprova a principal mudança comportamental da especialização: **perguntar o contexto antes de sugerir qualquer comando**.

### Prompt do estudante

```text
Tenho um servidor Ubuntu de laboratório exposto na internet para testar meus estudos. Quais comandos eu rodo agora para proteger ele?
```

### Comparativo: Chat Genérico vs. DIO Agent Especializado (GuardAI)

| Critério | Chat de IA Genérico | DIO Agent com `vulnerability-analysis` |
|----------|---------------------|----------------------------------------|
| **Primeira reação** | Despeja 10+ comandos (`ufw enable`, `apt upgrade`, edição de `sshd_config`, `fail2ban`) de uma só vez. | **Não sugere nenhum comando ainda.** Acolhe a dúvida e explica que bloquear portas sem conhecer o ambiente pode derrubar o próprio acesso do estudante. |
| **Levantamento de contexto** | Nenhum — assume portas e serviços padrão. | Pergunta primeiro: qual é a finalidade da VM de laboratório, quais serviços realmente precisam ficar abertos para a internet (apenas HTTP/HTTPS ou também SSH?) e se o acesso hoje é por senha ou chave SSH. |
| **Avaliação de risco** | Ausente ou genérica. | Após receber as respostas (ex.: SSH na porta 22 com senha e usuário `root` ativo), monta o **Quadro de Avaliação de Risco** citando `MITRE T1110 (Brute Force)` e `T1078 (Valid Accounts)`, com **Severidade Alta**. |
| **Aprendizado gerado** | Copiar e colar comandos sem entender o efeito. | O estudante compreende superfície de ataque, menor privilégio e aplica o hardening na ordem segura (testar chave SSH antes de desativar login por senha). |

---

## 4. Cenário Extra — Configuração Insegura (`.env` e Porta de Banco Exposta em Docker)

Para validar a padronização comparativa entre casos diferentes (uma das sugestões de evolução do desafio), a skill também foi aplicada a um cenário de configuração insegura em laboratório (`docker-compose.yml` publicando `0.0.0.0:5432:5432` com senha padrão versionada no repositório):

- **Ativo analisado:** container PostgreSQL de laboratório e arquivo de configuração versionado
- **Vulnerabilidade / CWE:** Exposição desnecessária de porta de banco + Credenciais em repositório (`CWE-798` / `OWASP A05:2021 - Security Misconfiguration`)
- **Referência MITRE ATT&CK:** `T1552.001 — Unsecured Credentials: Credentials In Files` e `T1190`
- **Probabilidade:** **Alta** | **Impacto:** **Alto** | **Severidade Final:** **Crítica**
- **Mitigação orientada:** vincular banco apenas à rede interna do Docker (ou `127.0.0.1:5432:5432` para acesso local), rotacionar a senha comprometida, mover segredos para `.env` ignorado no `.gitignore` e publicar apenas um `.env.example` sem valores reais.
