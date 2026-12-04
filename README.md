# CEI Luz — Controle de Despensa (MVP)

Aplicação web responsiva (PWA) e backend em Python/Flask para controle de entrada, consumo diário, validade (método PVPS) e alertas visuais de alimentos e fórmulas infantis no Centro de Educação Infantil (CEI) Luz, alinhada ao ODS 2 (Fome Zero e Agricultura Sustentável).

## Arquitetura e Tecnologias
- **Arquitetura:** Monolítica em 3 camadas (Apresentação PWA, Regras de Negócio e Persistência) integrada a PWA com suporte offline (Service Worker / IndexedDB/LocalStorage).
- **Backend:** Python 3.12 e Flask 3.0.
- **Banco de Dados:** PostgreSQL hospedado no Supabase (via SQLAlchemy).
- **Testes:** `unittest` (biblioteca padrão do Python).

## Requisitos Principais
- **RF01:** Cadastro de lotes vinculados aos insumos com data de validade e saldo inicial.
- **RF02:** Baixa diária de estoque com bloqueio de saldo negativo.
- **RF03:** Classificação e ordenação PVPS com semáforo acessível (cor + ícone + texto).
- **RF04 (Desejável):** Relatório mensal consolidado de movimentações.

## Segurança e Acessibilidade
- Autenticação com hash robusto (`bcrypt`), sessões protegidas e controles alinhados ao OWASP Top 10.
- Segredos isolados em variáveis de ambiente (`.env`), nunca versionados.
- Acessibilidade (RNF-A01): alvos de toque mínimos de 44x44 px, contraste ≥ 4.5:1 e redundância informativa nos alertas.
