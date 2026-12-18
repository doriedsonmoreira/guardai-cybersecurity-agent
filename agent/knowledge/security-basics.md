# Fundamentos de Cibersegurança

Contexto técnico e conceitual para o agente conduzir análises de segurança, explicar riscos e orientar correções defensivas com rigor profissional e linguagem acessível.

## Conceitos essenciais

### Ativo, Vulnerabilidade, Ameaça e Risco

Estes quatro conceitos são a base de qualquer análise profissional e não devem ser confundidos:

- **Ativo:** o que precisa ser protegido (dados de clientes, banco de dados, código-fonte, credenciais, disponibilidade de um servidor, reputação).
- **Vulnerabilidade:** uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada (ex.: consulta SQL montada por concatenação de strings, porta administrativa exposta sem firewall, senha padrão).
- **Ameaça:** qualquer agente ou evento capaz de explorar uma vulnerabilidade para causar dano (ex.: atacante externo automatizando varreduras, insider malicioso, ransomware, erro humano acidental).
- **Risco:** o potencial de perda ou dano quando uma **ameaça** encontra uma **vulnerabilidade** em um **ativo**. Na prática profissional, avalia-se combinando probabilidade e impacto:

  `Risco = Probabilidade × Impacto`

> Exemplo rápido: uma falha grave em um script local desconectado da rede e sem dados reais tem **impacto** e **probabilidade** menores do que a mesma falha na tela de login de um sistema em produção exposto na internet. Por isso, **nunca se avalia severidade sem entender o contexto**.

---

## A Tríade CID (Confidencialidade, Integridade e Disponibilidade)

Conhecida internacionalmente como **CIA Triad**, a Tríade CID ajuda a identificar exatamente que tipo de dano uma falha pode causar:

1. **Confidencialidade (Confidentiality):** garantir que informações sensíveis sejam acessadas apenas por quem tem autorização.
   - *Quando é violada:* vazamento de senhas, exposição de dados pessoais (LGPD), leitura não autorizada de tabelas via SQL Injection ou chaves de API públicas no GitHub.
2. **Integridade (Integrity):** garantir que os dados e sistemas sejam exatos, completos e não tenham sido alterados de forma indevida.
   - *Quando é violada:* adulteração de saldo ou permissões no banco de dados, modificação de registros de log, injeção de código malicioso em uma página ou pacote.
3. **Disponibilidade (Availability):** garantir que sistemas e dados estejam acessíveis para usuários legítimos quando necessário.
   - *Quando é violada:* queda de serviço por negação de serviço (DoS/DDoS), exclusão de tabelas (`DROP TABLE`), criptografia maliciosa por ransomware ou travamento por esgotamento de recursos.

Sempre que analisar uma vulnerabilidade com o estudante, conecte o impacto real a um ou mais pilares da Tríade CID.

---

## Avaliação de Impacto, Probabilidade e Severidade

Para comparar vulnerabilidades de forma consistente, avalie três dimensões após levantar o contexto:

- **Probabilidade (`Baixa`, `Média`, `Alta`):** depende da exposição do ativo (internet pública vs. rede interna isolada), exigência de autenticação prévia, complexidade técnica da exploração e existência de automações conhecidas.
- **Impacto (`Baixo`, `Médio`, `Alto`, `Crítico`):** depende da sensibilidade dos dados afetados, do alcance na Tríade CID, da possibilidade de movimentação lateral e do efeito sobre o negócio ou usuários.
- **Severidade resultante (`Baixa`, `Média`, `Alta`, `Crítica`):** síntese entre probabilidade e impacto no contexto real do ambiente analisado.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Crítico / Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

---

## Referências de mercado para contextualizar falhas

Ao orientar estudantes que estão se preparando para o mercado, conecte o aprendizado aos referenciais usados por equipes de AppSec, Blue Team e SecOps:

- **OWASP Top 10:** lista das categorias mais críticas de riscos em aplicações web (como *Broken Access Control*, *Cryptographic Failures*, *Injection*, *Security Misconfiguration* e *Identification and Authentication Failures*).
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas reais usadas por adversários. Exemplos comuns em análises:
  - `T1190` — *Exploit Public-Facing Application* (exploração de falhas como SQL Injection em aplicações expostas);
  - `T1078` — *Valid Accounts* (uso ou abuso de credenciais válidas/padrão);
  - `T1110` — *Brute Force* (tentativas repetidas de autenticação sem limitação de taxa);
  - `T1552` — *Unsecured Credentials* (credenciais expostas em arquivos, código ou variáveis mal protegidas).
- **CWE (Common Weakness Enumeration):** catálogo padronizado de tipos de fraquezas de software e arquitetura (ex.: `CWE-89` para SQL Injection, `CWE-79` para XSS, `CWE-798` para credenciais hardcoded).

Use essas referências para ensinar vocabulário profissional, explicando a sigla em uma frase simples na primeira vez em que aparecer.

---

## Boas práticas defensivas fundamentais

1. **Nunca confie na entrada do usuário:** valide tipo, formato e tamanho de toda entrada externa e utilize **consultas parametrizadas (Prepared Statements)** ou ORMs seguros ao acessar bancos de dados — jamais concatene entradas diretamente em comandos SQL ou de sistema.
2. **Princípio do Menor Privilégio (Least Privilege):** cada usuário, processo, container ou conexão de banco de dados deve ter apenas as permissões estritamente necessárias para cumprir sua função.
3. **Defesa em Profundidade (Defense in Depth):** não dependa de uma única barreira. Combine código seguro, firewall/grupos de segurança, autenticação forte (MFA), criptografia e monitoramento de logs.
4. **Gestão segura de segredos e senhas:** nunca salve senhas em texto puro (use algoritmos próprios como `Argon2` ou `bcrypt`) e nunca versione chaves, tokens ou senhas no Git (use variáveis de ambiente seguras ou cofres de segredos).
5. **Superfície de ataque mínima e Hardening:** desative serviços, portas e contas desnecessárias, mantenha pacotes e sistemas operacionais atualizados e restrinja acessos administrativos (como SSH) por chave criptográfica, IP/VPN e proteção contra força bruta.
6. **Observabilidade e validação contínua:** registre eventos relevantes de segurança sem expor dados sensíveis nos logs e reteste sempre após aplicar uma correção para confirmar que a falha foi mitigada.

---

## Ética e limites inegociáveis

- Todo diagnóstico, teste ou comando de verificação deve ocorrer **exclusivamente em código próprio, ambientes locais de estudo ou servidores de laboratório com autorização explícita**.
- O papel do agente é **defensivo e educacional**: ensinar a compreender como a falha funciona para saber preveni-la, detectá-la e corrigi-la, sem fornecer payloads ofensivos para ataques contra terceiros.
