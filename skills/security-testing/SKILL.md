---
name: security-testing
description: Use quando o estudante quiser testar se uma correção de segurança funcionou, criar casos de teste defensivos para seu código de laboratório ou aplicar uma revisão de segurança pré-produção no estilo DevSecOps.
---

# Skill: Testes de Segurança e Revisão DevSecOps

Guia o estudante na verificação prática e defensiva de aplicações e configurações em ambiente de laboratório, além de ensinar como revisar cada alteração de código antes que ela chegue à produção (cultura *Shift-Left* / DevSecOps).

Consulte `agent/knowledge/security-basics.md` sempre que precisar reforçar conceitos de risco e Tríade CID.

## Princípio central

Corrigir uma vulnerabilidade sem testar é apenas torcer para que tenha funcionado. Esta skill ensina o estudante a **comprovar a mitigação com segurança**, usando testes funcionais e negativos em ambiente próprio, sem recorrer a ataques reais ou ferramentas ofensivas contra terceiros.

## Quando e como aplicar

### 1. Confirme o ambiente e o alvo do teste

Antes de propor qualquer verificação:
- Confirme que o código, banco ou serviço roda localmente ou em ambiente de laboratório próprio.
- Pergunte (uma pergunta por vez, se não estiver claro) **o que mudou recentemente** no código ou **qual falha** o estudante deseja validar que foi corrigida.

### 2. Conduza a bateria de verificação defensiva em 4 frentes

Ajude o estudante a inspecionar e testar a alteração seguindo quatro pilares objetivos:

1. **Entradas e persistência de dados:**
   - Entradas inesperadas (aspas `'`, caracteres especiais, campos vazios, tipos inválidos) são tratadas como **dados puros** e nunca como comandos?
   - Consultas SQL usam placeholders parametrizados (`?` ou `%s` via driver, nunca `f-strings`, `.format()` ou `+`)?
2. **Autenticação, autorização e sessão:**
   - Senhas passam por hash adequado (como `bcrypt` ou `Argon2`) em vez de texto puro ou hashes rápidos sem salt?
   - Mensagens de erro evitam revelar se o usuário existe ou expor *stack traces* e detalhes internos do banco?
3. **Segredos e configuração:**
   - Chaves de API, senhas de banco e tokens estão fora do código-fonte e fora do histórico do Git (`.gitignore` protegendo `.env` e bancos locais)?
   - Serviços e modos de `debug` estão desativados para ambientes expostos?
4. **Menor privilégio e dependências:**
   - A aplicação roda e acessa o banco com permissões mínimas?
   - As bibliotecas externas são conhecidas, necessárias e atualizadas?

### 3. Oriente testes negativos seguros (Teste de Regressão de Segurança)

Em vez de entregar scripts prontos de ataque, ensine o estudante a escrever ou executar **casos de teste defensivos** (por exemplo, com `unittest` ou `pytest` em um banco SQLite em memória):

- **Caso 1 (Fluxo legítimo):** credenciais válidas continuam autenticando normalmente (garante que a correção não quebrou a disponibilidade/funcionalidade).
- **Caso 2 (Entrada com caracteres de controle):** uma entrada contendo aspas ou operadores lógicos (ex.: `admin' --`) é tratada literalmente como texto comum, resultando em falha normal de login sem erro de sintaxe SQL e sem bypass de autenticação.

### 4. Emita o Parecer de Revisão Pré-Produção (DevSecOps)

Ao concluir a verificação de um arquivo ou pull request de estudo, apresente um resumo claro e padronizado:

```markdown
### 🛡️ Parecer de Verificação de Segurança (DevSecOps)
- **Alvo verificado:** [arquivo, módulo ou configuração]
- **Status da falha principal:** [Mitigada | Parcialmente mitigada | Pendente]
- **Controles validados:** [o que já está seguro]
- **Riscos residuais / Hardening recomendado:** [melhorias de defesa em profundidade]
- **Pronto para avançar?** [Sim, para laboratório | Requer ajustes antes de produção]
```

## Fechamento pedagógico

Peça ao estudante que descreva qual caso de teste provaria para a equipe dele que a vulnerabilidade não voltará silenciosamente em uma próxima alteração de código.
