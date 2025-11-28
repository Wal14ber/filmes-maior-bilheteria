from utils import webscraping, clean_data, plot

#instrução:
# A partir da tabela em https://pt.wikipedia.org/wiki/lista_de_filmes_de_maior_bilheteria
#criar um grafico dos top 10 diretores e top 10 distribuidoras com maior bilheteria mundial.


#data extraction
df = webscraping()
print(df.head())


#  # data cleaning
df = clean_data(df)
print(df)





# # visualization
plot(df)





