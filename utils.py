from pandas import DataFrame, read_html
from selenium.webdriver import Chrome
from time import sleep
import matplotlib.pyplot as plt
from io import StringIO
from matplotlib import rcParams
from matplotlib.ticker import StrMethodFormatter


def webscraping() -> DataFrame:
    driver = Chrome()
    driver.get("https://pt.wikipedia.org/wiki/lista_de_filmes_de_maior_bilheteria")
    sleep(5)  # espera a página carregar

    html = driver.page_source
    driver.quit()

    return read_html(StringIO(html))[0]


def clean_data(df: DataFrame) -> DataFrame:
    # 1) Diretor pode ter mais de um por filme -> separar em linhas
    print(df['Diretor(a)'])
    df['Diretor(a)'] = df['Diretor(a)'].str.split('/')
    df = df.explode('Diretor(a)')
    df['Diretor(a)'] = df['Diretor(a)'].str.strip()

    # 2) Limpar a coluna de bilheteria
    df['Bilheteria (US$)'] = (
        df['Bilheteria (US$)']
        .astype(str)
        .str.replace('\u00a0', '', regex=False)  # espaço especial do HTML
        .str.replace(' ', '', regex=False)      # espaços normais
        .str.replace('.', '', regex=False)      # pontos de milhar
        .str.replace(',', '.', regex=False)     # vírgula decimal, se existir
        .str.strip()
        .astype('int64')
    )

    # 3) Agrupar por diretor e somar bilheteria
    df = df.groupby('Diretor(a)')['Bilheteria (US$)'].sum()
    df = df.sort_values(ascending=False)

    return df[:10]  # top 10 diretores


def plot(df: DataFrame):
    # Configurações globais de fonte
    rcParams['font.size'] = 12
    rcParams['font.family'] = 'sans-serif'
    rcParams['font.sans-serif'] = 'Arial'

    fig, ax = plt.subplots()
    ax: plt.axes

    ax.set_title('Top 10 Diretores')
    ax.set_xlabel('Diretor(a)')
    ax.set_ylabel('Bilheteria Total (US$)')

    bars = ax.bar(df.index, df.values)

    # Rótulos de valor em cima das barras
    ax.bar_label(bars, fmt='${:,.0f}', size=12)

    # Grade horizontal
    ax.grid(axis='y')

    # Rotação dos rótulos do eixo X
    ax.tick_params(axis='x', labelrotation=45)

    # Formatação do eixo Y como dinheiro
    ax.yaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))

    plt.subplots_adjust(0.12,0.2,0.98,0.95)
    

    # Se isso der erro no seu ambiente, pode comentar:
    try:
        plt.get_current_fig_manager().window.state('zoomed')
    except Exception:
        pass

    plt.show()


