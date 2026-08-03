# Regras de Análise Financeira

Este documento descreve todas as análises realizadas após a etapa de validação da planilha.

---

# Objetivo

Transformar uma planilha validada em informações úteis sobre receitas, despesas, investimentos e hábitos financeiros do usuário.

---

# Estatísticas Gerais

| Informação | Regra |
|------------|-------|
| Total de receitas | Somar todos os valores cujo Tipo = Receita |
| Total de despesas | Somar todos os valores cujo Tipo = Despesa |
| Saldo total | Receitas - Despesas |
| Receita média mensal | Média das receitas agrupadas por mês |
| Média de gastos por mês | Média das despesas agrupadas por mês |
| Número de movimentações por mês | Contar quantas movimentações ocorreram em cada mês |
| Ticket médio das despesas | Média dos valores classificados como Despesa |
| Taxa de economia | (Saldo ÷ Total de Receitas) × 100 |

---

# Análises por Categoria

| Informação | Regra |
|------------|-------|
| Total gasto por categoria | Somar todas as despesas agrupadas por categoria |
| Percentual gasto por categoria | (Total da categoria ÷ Total das despesas) × 100 |
| Categoria com maior gasto | Categoria cuja soma das despesas é a maior |
| Categoria com menor gasto | Categoria cuja soma das despesas é a menor |

---

# Análises Mensais

| Informação | Regra |
|------------|-------|
| Total gasto por mês | Somar todas as despesas de cada mês |
| Total recebido por mês | Somar todas as receitas de cada mês |
| Saldo de cada mês | Receitas - Despesas do mês |
| Mês com maior gasto | Identificar o mês cuja soma das despesas foi a maior |
| Mês com maior receita | Identificar o mês cuja soma das receitas foi a maior |
| Categoria com maior gasto em cada mês | Para cada mês, identificar a categoria com maior soma de despesas |
| Número de movimentações por mês | Contar quantas movimentações ocorreram em cada mês |

---

# Rankings

| Informação | Regra |
|------------|-------|
| Top 5 maiores despesas | Ordenar as despesas em ordem decrescente |
| Top 5 maiores receitas | Ordenar as receitas em ordem decrescente |

---

# Investimentos

| Informação | Regra |
|------------|-------|
| Total investido | Somar todas as movimentações da categoria "Investimentos" |
| Percentual da renda investido | (Valor investido ÷ Total de receitas) × 100 |
| Média mensal investida | Média do valor investido por mês |
| Mês em que mais investiu | Identificar o mês com maior soma na categoria "Investimentos" |