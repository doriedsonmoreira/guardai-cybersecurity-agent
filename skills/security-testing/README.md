# Skill: Testes de Segurança e Revisão DevSecOps (`security-testing`)

## Por que esta melhoria foi criada?

Uma das evoluções sugeridas nas aulas pela Expert Isadora é expandir o DIO Agent com uma **skill de testes de segurança** e trazer a mentalidade **DevSecOps** para o fluxo de desenvolvimento — analisando e validando cada alteração antes que ela siga para produção.

Enquanto a skill [`vulnerability-analysis`](../vulnerability-analysis/README.md) foca em investigar o contexto, diagnosticar falhas e avaliar **Impacto, Probabilidade e Severidade**, a skill `security-testing` entra na etapa seguinte do ciclo de engenharia segura:

- Validar na prática se uma correção (como trocar concatenação SQL por consultas parametrizadas) realmente mitigou a falha;
- Guiar a criação de **testes de regressão defensivos** (casos positivos e negativos em banco local/em memória) para impedir que a falha volte no futuro;
- Aplicar um checklist enxuto de **revisão pré-produção (Shift-Left / DevSecOps)** cobrindo entradas, autenticação, segredos e menor privilégio.

---

## Como usar no estudo diário

Experimente pedir ao agente no seu harness:

```text
Acabei de corrigir uma falha no meu projeto local lab/app.py. Quero fazer uma bateria de testes de segurança defensivos e uma revisão estilo DevSecOps antes de publicar a alteração.
```

Ou:

```text
Estou prestes a abrir um Pull Request com uma rota nova de autenticação. Me conduza por um checklist de testes de segurança para garantir que não estou introduzindo vulnerabilidades.
```

---

## Arquivos relacionados

- [`SKILL.md`](SKILL.md): roteiro passo a passo usado pelo agente.
- [`../vulnerability-analysis/SKILL.md`](../vulnerability-analysis/SKILL.md): diagnóstico inicial e avaliação estruturada de risco.
- [`../../lab/test_security.py`](../../lab/test_security.py): exemplo real de teste automatizado defensivo comprovando a mitigação de SQL Injection no laboratório.
