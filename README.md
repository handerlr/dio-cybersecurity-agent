# DIO Cybersecurity Agent — Mentor de Análise de Vulnerabilidades

Evolução do repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent) transformado em um **mentor de cibersegurança defensiva** executado no **Hermes**. Em vez de devolver respostas prontas ou comandos genéricos, o agente segue um processo estruturado: entende o contexto, avalia risco de forma padronizada e orienta a correção e a validação.

> **Aviso de uso ético:** todos os testes deste projeto foram realizados exclusivamente em código próprio e ambiente local de laboratório.

---

## 🎯 Especialização e Motivação

O agente foi especializado em **AppSec e Análise de Vulnerabilidades** usando apenas arquivos de contexto (`SKILL.md`, conhecimento, persona e `AGENTS.md`), sem treinar nenhum modelo.

**Por que essa abordagem?**
- Em cibersegurança, sugerir comandos sem conhecer o ambiente, a exposição e os dados envolvidos gera recomendações imprecisas ou arriscadas.
- Ao forçar a coleta de contexto antes da resposta, o agente passa a conduzir a conversa como um profissional de segurança faria.

---

## 📂 Arquivos Criados e Alterados

| Arquivo | Ação | Descrição |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | **Criado** | Roteiro obrigatório com regras defensivas, perguntas de contexto, identificação técnica (CWE/MITRE ATT&CK), avaliação de risco e validação. |
| `skills/vulnerability-analysis/README.md` | **Criado** | Documentação legível para pessoas explicando quando e como a skill é acionada. |
| `agent/knowledge/security-basics.md` | **Criado** | Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CIA e boas práticas defensivas. |
| `agent/persona.md` | **Alterado** | Adicionada a seção de especialização em cibersegurança defensiva e postura de mentor de AppSec. |
| `AGENTS.md` | **Alterado** | Incluída a linha da skill `vulnerability-analysis` na tabela de skills para que o agente saiba quando acioná-la. |
| `agent/app.py` | **Criado** | Aplicação Python/SQLite local usada para testar detecção e mitigação de SQL Injection (versão final já parametrizada). |

---

## ✨ Melhoria Escolhida

**Padronização do formato de saída de risco ligado à tríade CIA.**

Toda análise de vulnerabilidade agora retorna sempre a mesma estrutura para facilitar a comparação entre diferentes achados de código ou infraestrutura:

- **Impacto:** Baixo | Médio | Alto | Crítico (justificado pela tríade Confidencialidade, Integridade e Disponibilidade)
- **Probabilidade:** Baixa | Média | Alta
- **Severidade Final:** Baixa | Média | Alta | Crítica

---

## 🚀 Como Rodar no Hermes

1. **Clone o repositório:**
   ```powershell
   git clone [https://github.com/handerlr/dio-cybersecurity-agent.git](https://github.com/handerlr/dio-cybersecurity-agent.git)
   cd dio-cybersecurity-agent
   ```

2. **Abra o terminal dentro da pasta do projeto** e execute:
   ```powershell
   hermes
   ```
   > Se o `hermes` for aberto fora da pasta do projeto, ele não carrega o `AGENTS.md` nem as skills.

3. **Teste o agente com os prompts de exemplo:**
   - **Análise de código:** *"Atue como especialista em AppSec. Analise o arquivo `agent/app.py`, encontre a falha, explique o risco, cite a técnica do MITRE ATT&CK e reescreva o código de forma segura."*
   - **Revalidação pós-correção:** *"Já apliquei a consulta parametrizada no `agent/app.py`. Faça uma nova varredura e confirme se o SQL Injection foi mitigado."*
   - **Cenário aberto:** *"Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixá-lo seguro?"*

---

## 📸 Evidências e Prints

### 1. Análise do `agent/app.py` vulnerável (SQL Injection)
![1.1-Análise da versão vulnerável do app.py - Pergunta](docs/prints/01.1-analise-vulneravel.png)

![1.2-Análise da versão vulnerável do app.py - Resposta](docs/prints/01.2-analise-vulneravel.png)

### 2. Revalidação após consulta parametrizada
![2.1-Revalidação após correção do SQL Injection - Pergunta](docs/prints/02.1-revalidacao-corrigido.png)

![2.1-Revalidação após correção do SQL Injection - Resposta](docs/prints/02.2-revalidacao-corrigido.png)

### 3. Perguntas de contexto em cenário aberto (Ubuntu de laboratório)
![3-Agente coletando contexto antes de sugerir comandos - pergunta e Resposta](docs/prints/03-perguntas-contexto.png)

---

## 👨‍💻 Autor

Desenvolvido por **Anderson Lemos Ribeiro** (`@handerlr`) como entrega do desafio de especialização do DIO Agent.