# Revisão Técnica — MVP CEI Luz (Controle de Despensa)

## 1. Arquitetura em 3 Camadas
- Separação entre camada de apresentação (PWA mobile-first com suporte offline), camada de negócio (regras em Python/Flask) e camada de persistência (PostgreSQL/Supabase via SQLAlchemy).

## 2. Regras de Negócio e Legibilidade (RF01, RF02, RF03)
- Validação de lotes, data de validade e saldo inicial.
- Bloqueio explícito de baixa que resulte em saldo negativo.
- Ordenação pelo método PVPS com semáforo acessível (cor + ícone + texto).

## 3. Segurança e Acessibilidade (RNF01, RNF02, RNF-A01)
- Segredos em variáveis de ambiente (`.env`), nunca versionados.
- Consultas parametrizadas via ORM, hash de senha com `bcrypt` e perfis de acesso.
- Botões com área mínima de 44x44 px e contraste adequado.
