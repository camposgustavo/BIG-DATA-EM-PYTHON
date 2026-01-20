import pandas as pd 
import plotly.express as px

#opção com a base de dados na mesma pasta do código 
tabela = pd.read_csv("cancelamentos_sample.csv")

print(tabela)

# tratamento de dados

tabela = tabela.drop(columns="CustomerID")
print(tabela)

#valores vazios - excluir linhas com valores vazios
print(tabela.info())

tabela = tabela.dropna()
print(tabela.info())

# análise inicial dos cancelamentos 

#quantidade de clientes cancelados e ativos
print(tabela["cancelou"].value_counts())

# em porcentagem 
print(tabela["cancelou"].value_counts(normalize=True))
#formatando o percentual 
print(tabela["cancelou"].value_counts(normalize=True).map("{:.1%}".format))

# tempo de duração dos contratos

print(tabela["duracao_contrato"].value_counts(normalize=True))

#criando uma tabela formatada para a duração do contrato
tabela_formatada = tabela["duracao_contrato"].value_counts().reset_index()
tabela_formatada.columns = ["Duração do Contrato", "Quantidade"] #Nome das Colunas
tabela_formatada ["Percentual (%)"] = (tabela_formatada["Quantidade"] / tabela_formatada ["Quantidade"].sum() * 100).round(2).astype(str) + " %" 

print(tabela_formatada)

#análise por tipo de assinatura 

print(tabela["assinatura"].value_counts(normalize=True))

#Gerando gráfico para análise 

coluna = "duracao_contrato"  # Defina aqui o nome da coluna que deseja analisar
grafico = px.histogram(tabela, x=coluna, color="cancelou", width=660)
grafico.show()

#criação de múltiplos gráficos 
for coluna in tabela.columns: 
    grafico = px.histogram(tabela, x=coluna, color="cancelou", width=660) 
    grafico.show()