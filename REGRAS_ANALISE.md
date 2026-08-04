# Regras de Análise Financeira

Este documento descreve todas as análises realizadas após a etapa de validação da planilha.

---

# Objetivo

Transformar uma planilha validada em informações úteis sobre receitas, despesas, investimentos e hábitos financeiros do usuário.

---

# Estatísticas Gerais

| Informação | Regra |
|------------|-------|
| Total de receitas | Somar todos os valores cujo Tipo = Receita | ok
| Total de despesas | Somar todos os valores cujo Tipo = Despesa | ok
| Saldo total | Receitas - Despesas | ok
| Receita média mensal | Média das receitas agrupadas por mês | ok
| Média de gastos por mês | Média das despesas agrupadas por mês | ok
| Média de receitas por mês | Média das receitas agrupadas por mês | ok
| Número de movimentações por mês | Contar quantas movimentações ocorreram em cada mês | ok
| Ticket médio das despesas | Média dos valores classificados como Despesa |  ok
| Taxa de economia | (Saldo ÷ Total de Receitas) × 100 | ok

---

# Análises por Categoria

| Informação | Regra |
|------------|-------|
| Total gasto por categoria | Somar todas as despesas agrupadas por categoria | ok
| Percentual gasto por categoria | (Total da categoria ÷ Total das despesas) × 100 | ok
| Categoria com maior gasto | Categoria cuja soma das despesas é a maior | ok 
| Categoria com menor gasto | Categoria cuja soma das despesas é a menor | ok

---

# Análises Mensais

| Informação | Regra |
|------------|-------|
| Saldo de cada mês | Receitas - Despesas do mês |ok
| Mês com maior gasto | Identificar o mês cuja soma das despesas foi a maior | ok
| Mês com maior receita | Identificar o mês cuja soma das receitas foi a maior | ok
| Mês com menor gasto | Identificar o mês cuja soma das despesas foi a menor | ok
| Mês com menor receita | Identificar o mês cuja soma das receitas foi a menor | ok
| Categoria com maior gasto em cada mês | Para cada mês, identificar a categoria com maior soma de despesas | ok

---

# Rankings

| Informação | Regra |
|------------|-------|
| Top 5 maiores despesas | Ordenar as despesas em ordem decrescente | ok
| Top 5 maiores receitas | Ordenar as receitas em ordem decrescente | ok

---