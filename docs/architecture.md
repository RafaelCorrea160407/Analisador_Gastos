# Documentação Arquitetural: Financial Insights V2

Este documento estabelece a arquitetura aprovada para o **Financial Insights V2**, consolidando os objetivos, fluxo de dados, modelo relacional, divisão de responsabilidades, decisões aprovadas e itens pendentes.

---

## 1. Objetivo da V2

O objetivo do Financial Insights V2 é evoluir a aplicação atual — que trabalha exclusivamente com arquivos em memória — para uma **Arquitetura Orientada a Dados com persistência relacional**.

A V2 garante:
- **Persistência de Dados**: Armazenamento histórico durável de todas as movimentações e importações.
- **Prevenção de Duplicidade**: Garantia de que uma mesma planilha não seja importada mais de uma vez.
- **Processamento Eficiente**: Deslocamento dos cálculos e agregações analíticas de memória (Pandas) para a engine SQL do banco de dados.
- **Integridade Relacional**: Garantia de consistência por meio de chaves estrangeiras, restrições e tipos de dados estritos.

---

## 2. Arquitetura Atual (V1)

A versão V1 opera como um monólito de script em memória:
- **Entrada de Dados**: Leitura de arquivos `.xlsx` ou `.csv` via Pandas (`entrada.py`).
- **Validação e Preparação**: Laços iterativos em Python (`validacao.py`, `pipeline.py`) com mutações in-place no DataFrame.
- **Análise Financeira**: Cálculo de métricas e agregações em RAM via Pandas (`analise.py`), reexecutando múltiplos filtros e agrupamentos a cada interação.
- **Interface e Relatórios**: Visualização interativa no Streamlit (`dashboard.py`), geração de gráficos locais (`graficos.py`) e exportação de PDF corporativo via ReportLab (`pdf.py`).
- **Limitação Principal**: Sem persistência entre sessões. Todo o estado é descartado ao fechar a aplicação, e não há histórico acumulado de períodos anteriores.

---

## 3. Arquitetura Proposta (V2)

A V2 adota uma **Arquitetura Orientada a Dados e em Camadas**, desacoplando a ingestão, a regra de negócio, a persistência relacional e a interface de apresentação.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   1. CAMADA DE APRESENTAÇÃO (UI)                       │
│          Streamlit Dashboard | Plotly Charts | ReportLab PDF           │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ (Consultas & Exibição)
┌───────────────────────────────────▼────────────────────────────────────┐
│                    2. CAMADA DE CONSULTAS (SQL)                        │
│         Agregações, Filtros por Período e Métricas Financeiras         │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ (Persistência & Integridade)
┌───────────────────────────────────▼────────────────────────────────────┐
│              3. BANCO DE DADOS RELACIONAL (Supabase)                   │
│          PostgreSQL: importacoes, movimentacoes, categorias, tipos     │
└───────────────────────────────────▲────────────────────────────────────┘
                                    │ (Inserção de Dados Validados)
┌───────────────────────────────────┴────────────────────────────────────┐
│              4. CAMADA DE INGESTÃO E VALIDAÇÃO (Python)                │
│    Excel/CSV ➔ Pandas ➔ Validação ➔ Hash SHA-256 ➔ Carga no Banco     │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 4. Fluxo de Dados

O fluxo de dados da V2 segue estritamente as seguintes etapas:

```
[ Arquivo Excel / CSV ]
          │
          ▼
[ Python / Pandas ] ──► Parsing e leitura inicial do arquivo bruto
          │
          ▼
[ Validação e Preparação ] ──► Limpeza, validação de regras e cálculo do Hash SHA-256
          │
          ▼
[ PostgreSQL / Supabase ] ──► Inserção durável e verificação de duplicidade por Hash
          │
          ▼
[ Consultas SQL ] ──► Agregações, somatórios, médias e rankings executados no banco
          │
          ▼
[ Streamlit ] ──► Exibição gráfica e relatórios visuais na interface
```

---

## 5. Responsabilidades de Cada Camada

### 5.1. Responsabilidades de Python / Pandas
- **Ingestão de Arquivos**: Leitura de arquivos heterogêneos `.xlsx` e `.csv` (`pd.read_csv`, `pd.read_excel`).
- **Validação de Estrutura e Dados**: Verificação de colunas obrigatórias, preenchimento de campos, tipos válidos e conversão de formatos de data.
- **Cálculo de Hash Criptográfico**: Gerar o hash SHA-256 do conteúdo bruto da planilha para controle de duplicidade.
- **Orquestração da Interface**: Renderização dinâmica de widgets, controle de sessão e navegação no Streamlit.
- **Geração de Documentos**: Montagem de relatórios corporativos em PDF utilizando ReportLab.
- **Integração com IA**: Formatação dos resumos analíticos e comunicação com a API da OpenAI.

### 5.2. Responsabilidades do PostgreSQL / SQL
- **Persistência Relacional**: Armazenamento durável e transacional (ACID) de todas as importações e movimentações.
- **Integridade Referencial**: Garantia de relacionamentos via Chaves Estrangeiras (`FK`).
- **Aplicação de Constraints**: Garantia de valores não nulos (`NOT NULL`), validação de domínios (`CHECK`) e unicidade (`UNIQUE`).
- **Garantia de Unicidade de Arquivos**: Bloqueio no nível de banco de dados para planilhas com o mesmo hash SHA-256.
- **Processamento Analítico**: Execução otimizada de somatórios (`SUM`), médias (`AVG`), agrupamentos (`GROUP BY`), truncamento de datas (`DATE_TRUNC`) e rankings (`ORDER BY ... LIMIT`).

---

## 6. Modelo Relacional e Tabelas

O banco de dados PostgreSQL hospedado no Supabase será composto por **4 tabelas principais**:

```
 ┌──────────────────────┐         ┌─────────────────────────┐
 │     importacoes      │         │      movimentacoes      │
 ├──────────────────────┤         ├─────────────────────────┤
 │ id (PK)              │1       N│ id (PK)                 │
 │ nome_arquivo         ├─────────┤ importacao_id (FK)      │
 │ hash_arquivo (UNIQUE)│         │ categoria_id (FK)       ├─────┐
 │ data_importacao      │         │ tipo_id (FK)            ├──┐  │
 │ total_linhas         │         │ data_movimentacao       │  │  │
 └──────────────────────┘         │ descricao               │  │  │
                                  │ valor                   │  │  │
                                  └─────────────────────────┘  │  │
                                                               │  │
 ┌──────────────────────┐                                      │  │
 │      categorias      │1                                    N│  │
 ├──────────────────────┼──────────────────────────────────────┘  │
 │ id (PK)              │                                         │
 │ nome (UNIQUE)        │                                         │
 └──────────────────────┘                                         │
                                                                  │
 ┌──────────────────────┐                                         │
 │        tipos         │1                                       N│
 ├──────────────────────┼─────────────────────────────────────────┘
 │ id (PK)              │
 │ nome (UNIQUE)        │
 └──────────────────────┘
```

### 6.1. Detalhamento das Tabelas

#### 1. `importacoes`
Armazena os metadados dos arquivos importados.
- `id` (BIGINT / SERIAL, PK): Chave primária.
- `nome_arquivo` (VARCHAR(255), NOT NULL): Nome original do arquivo importado.
- `hash_arquivo` (VARCHAR(64), UNIQUE, NOT NULL): Hash SHA-256 do conteúdo do arquivo.
- `data_importacao` (TIMESTAMPTZ, DEFAULT NOW()): Data e hora em que a importação ocorreu.
- `total_linhas` (INTEGER, NOT NULL): Quantidade de linhas importadas do arquivo.

#### 2. `categorias`
Tabela de domínio com as categorias permitidas.
- `id` (INTEGER / SERIAL, PK): Chave primária.
- `nome` (VARCHAR(100), UNIQUE, NOT NULL): Nome da categoria (ex: 'Alimentação', 'Transporte', 'Moradia', etc.).

#### 3. `tipos`
Tabela de domínio com os tipos de movimentação.
- `id` (INTEGER / SERIAL, PK): Chave primária.
- `nome` (VARCHAR(50), UNIQUE, NOT NULL): Tipo de movimentação ('Receita' ou 'Despesa').

#### 4. `movimentacoes`
Tabela fato contendo cada lançamento financeiro validado.
- `id` (BIGINT / SERIAL, PK): Chave primária.
- `importacao_id` (BIGINT, FK -> `importacoes.id`, NOT NULL): Vínculo com a importação de origem.
- `categoria_id` (INTEGER, FK -> `categorias.id`, NOT NULL): Vínculo com a categoria.
- `tipo_id` (INTEGER, FK -> `tipos.id`, NOT NULL): Vínculo com o tipo (Receita/Despesa).
- `data_movimentacao` (DATE, NOT NULL): Data em que a movimentação financeira ocorreu.
- `descricao` (VARCHAR(255), NOT NULL): Descrição do lançamento.
- `valor` (NUMERIC(12, 2), NOT NULL, CHECK (valor >= 0)): Valor monetário positivo.

---

## 7. Estratégia de Identificação de Planilhas Duplicadas

### 7.1. Mecanismo de Identificação
1. No momento do upload da planilha no Streamlit, a camada Python lê os bytes do arquivo e gera a assinatura criptográfica usando o algoritmo **SHA-256**.
2. Antes de realizar qualquer inserção de movimentações, o sistema tenta registrar a nova linha na tabela `importacoes` contendo o `hash_arquivo`.
3. A coluna `hash_arquivo` é protegida por uma restrição **`UNIQUE`** no PostgreSQL.

### 7.2. Comportamento Esperado em Caso de Duplicidade
Caso o mesmo arquivo (ou um arquivo com conteúdo exatamente idêntico) seja enviado novamente:
1. O PostgreSQL/Supabase rejeitará a tentativa de inserção devido à violação da restrição `UNIQUE` em `hash_arquivo`.
2. **Nenhuma nova movimentação será criada no banco de dados**, mantendo a base 100% íntegra e sem duplicidades.
3. A aplicação capturará essa exceção de forma amigável e exibirá um alerta na interface Streamlit.
4. **Mensagem ao usuário**: *"A planilha enviada já foi importada anteriormente e não pode ser processada novamente."*

---

## 8. Decisões Arquiteturais

### 8.1. Decisões Aprovadas
1. **Banco de Dados**: Adopção do PostgreSQL hospedado na plataforma **Supabase**.
2. **Modelo Relacional**: Estrutura composta por 4 tabelas (`importacoes`, `movimentacoes`, `categorias`, `tipos`) com relacionamentos 1:N estabelecidos.
3. **Fluxo de Processamento**: Ingestão via Excel/CSV ➔ Validação em Python/Pandas ➔ Carga no PostgreSQL/Supabase ➔ Consultas analíticas em SQL ➔ Exibição no Streamlit.
4. **Desduplicação de Arquivos**: Controle via Hash SHA-256 na tabela `importacoes` com restrição `UNIQUE`.
5. **Tratamento de Duplicidade**: Bloqueio total de novos registros ao detectar hash repetido + mensagem clara ao usuário.

### 8.2. Decisões Pendentes (Aguardando Definição Futura)
- **[Pendente] Driver / Driver Manager de Banco em Python**: Escolha entre a biblioteca `psycopg3` direta ou abstração via `SQLAlchemy Core` (`psycopg3`).
- **[Pendente] Ferramenta de Migração SQL**: Definição entre uso de scripts SQL manuais de DDL no console do Supabase ou controle automatizado por migrações Alembic.
- **[Pendente] Suporte a Multi-inquilino (Multi-tenant)**: Se a aplicação será estritamente para um único usuário/conta ou se no futuro o esquema precisará de isolamento por `usuario_id` ou `conta_id`.
- **[Pendente] Política de Caching no Streamlit**: Estratégia de invalidação do `st.cache_data` ao realizar novas importações para atualização dos gráficos.

---

## 9. Roadmap de Implementação

- **Fase 1: Preparação do Ambiente e DDL (Supabase)**
  - Criação das tabelas `importacoes`, `categorias`, `tipos` e `movimentacoes` no Supabase com suas respectivas chaves, restrições `UNIQUE`, `CHECK` e `FK`.
  - Carga inicial das tabelas de domínio (`categorias` e `tipos`).

- **Fase 2: Conexão e Persistência em Python**
  - Implementação do módulo de conexão com o Supabase.
  - Desenvolvimento da função de geração de Hash SHA-256.
  - Implementação dos repositórios de inserção em lote (`bulk insert`).

- **Fase 3: Refatoração do Fluxo de ETL e Tratamento de Erros**
  - Integração da validação existente ao novo fluxo de ingestão no banco.
  - Implementação do bloqueio e exibição da mensagem de aviso ao usuário quando um hash duplicado for detectado.

- **Fase 4: Migração das Análises para SQL**
  - Reescrita das funções de `analise.py` para executarem consultas SQL agregadas diretamente no Supabase.
  - Criação de visões SQL (`Views`) para consolidação mensal e por categoria.

- **Fase 5: Integração Completa do Dashboard e Testes**
  - Atualização do `dashboard.py` para consumir dados das consultas SQL.
  - Realização de testes de ponta a ponta (importação inicial, tentativa de reimportação duplicada, navegação no dashboard e exportação de PDF).
