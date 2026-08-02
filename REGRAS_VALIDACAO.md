# Regras de Validação da Planilha

Este documento descreve todas as regras que a planilha deve seguir para que o sistema consiga realizar a análise dos dados corretamente.

---

# Estrutura da planilha

A planilha obrigatoriamente deve possuir as seguintes colunas:

| Coluna | Obrigatória |
|----------|:----------:|
| Data | ✅ |
| Descrição | ✅ |
| Categoria | ✅ |
| Tipo | ✅ | 
| Valor | ✅ | 

Caso alguma coluna obrigatória não exista, o programa deve interromper a execução e informar ao usuário qual coluna está faltando.

---

# Regras de Validação

## Estrutura

| Regra | Ação |
|--------|------|
| Planilha vazia | Encerrar programa | ok
| Coluna obrigatória ausente | Encerrar programa | ok
| Colunas duplicadas | Encerrar programa | ok
| Arquivo diferente de `.xlsx` | Encerrar programa | ok

---

## Data

| Regra | Ação |
|--------|------|
| Campo vazio | Ignorar linha | ok
| Data inválida | Ignorar linha | ok
| Data em outro formato válido | Normalizar para `DD/MM/AAAA` | ok

Exemplos:

```
2026-07-31
31-07-2026
31/07/2026
```

↓

```
31/07/2026
```

---

## Descrição

| Regra | Ação |
|--------|------|
| Campo vazio | Ignorar linha |
| Espaços extras | Remover automaticamente |
| Primeira letra maiúscula | Normalizar automaticamente |

Exemplo:

```
   mercado extra
```

↓

```
Mercado Extra
```

---

## Categoria

| Regra | Ação |
|--------|------|
| Campo vazio | Ignorar linha |
| Espaços extras | Remover automaticamente |
| Diferença apenas entre maiúsculas/minúsculas | Normalizar automaticamente |
| Qualquer categoria nova | Aceitar |

Exemplo:

```
ibmec
IBMEC
Ibmec
```

↓

```
Ibmec
```

---

## Tipo

Valores aceitos:

- Receita
- Despesa

| Regra | Ação |
|--------|------|
| Campo vazio | Ignorar linha |
| Receita/receita/RECEITA | Normalizar para `Receita` |
| Despesa/despesa/DESPESA | Normalizar para `Despesa` |
| Qualquer outro valor | Ignorar linha |
| Valores negativos | Ignorar linha e informar ao usuário |
| Mais de duas casas decimais | Arredondar para duas casas |


---

## Valor

| Regra | Ação |
|--------|------|
| Campo vazio | Ignorar linha |
| Não numérico | Ignorar linha |
| Número negativo | Ignorar linha |
| Valor igual a zero | Ignorar linha |
| Mais de duas casas decimais | Arredondar para duas casas |

---

# Normalizações

O sistema deve automaticamente:

- remover espaços no início e no fim dos textos;
- substituir múltiplos espaços por apenas um;
- padronizar maiúsculas e minúsculas;
- padronizar datas;
- padronizar Receita/Despesa.

---

# Linhas ignoradas

Toda linha ignorada deve ser registrada em um relatório contendo:

- número da linha;
- motivo da exclusão.

Exemplo:

| Linha | Motivo |
|--------|---------|
| 14 | Valor inválido |
| 28 | Categoria vazia |
| 31 | Data inválida |

---

# Resultado da Validação

Ao final da validação, o sistema deve informar:

- Total de linhas da planilha;
- Linhas válidas;
- Linhas corrigidas automaticamente;
- Linhas ignoradas;
- Motivos das exclusões.

Caso nenhuma linha válida permaneça após a validação, o programa deve interromper a execução.