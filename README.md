# 🎬 Filmes de Maior Bilheteria – Webscraping e Análise

Este projeto faz o **webscraping da tabela de filmes de maior bilheteria mundial** da Wikipédia e gera um **gráfico com os 10 diretores mais lucrativos**, somando a bilheteria de todos os filmes em que eles aparecem.

É um projeto de estudo para praticar:

- Coleta de dados na web (webscraping)
- Limpeza e transformação de dados com Pandas
- Visualização de dados com Matplotlib
- Uso de Git e GitHub para versionamento

---

## 🧱 Tecnologias utilizadas

- **Python 3.x**
- [Pandas](https://pandas.pydata.org/) – para manipulação de dados  
- [Selenium](https://www.selenium.dev/) – para abrir o navegador e capturar o HTML  
- [Matplotlib](https://matplotlib.org/) – para gerar o gráfico
- **lxml / html5lib** – usados internamente pelo `pandas.read_html` para ler a tabela da página

---

## 📂 Estrutura do projeto

```text
filmes-maior-bilheteria/
├── main.py          # Arquivo principal: orquestra o fluxo (scraping → limpeza → gráfico)
├── utils.py         # Funções de webscraping, tratamento dos dados e plotagem
├── ERROS E SOLUÇÕES DESTE PROJETO.odt  # Registro dos erros encontrados e como foram resolvidos
└── __pycache__/     # Arquivos gerados automaticamente pelo Python (podem ser ignorados)
# filmes-maior-bilheteria
Webscraping + análise dos filmes de maior bilheteria mundial
