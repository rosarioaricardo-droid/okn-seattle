import matplotlib.pyplot as plt

from analysis import column, count_by_weather, temp_by_period
from load_data import ROOT, load_data


def save(fig, ax, title, xlabel, ylabel, name):
    # Заголовок, подписи осей и сохранение графика (Para mim: põe o título e os nomes dos eixos e guarda o gráfico em charts/)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.savefig(ROOT / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    rows = load_data()
    (ROOT / "charts").mkdir(exist_ok=True)

    # Линейный график: температура по месяцам (Para mim: gráfico de linha com a média da temp_max por mês)
    months = temp_by_period(rows, 5, 7)
    fig, ax = plt.subplots()
    ax.plot(list(months), list(months.values()), marker="o")
    save(fig, ax, "Температура по месяцам", "Месяц", "Средняя макс., °C", "line.png")
    
    # Столбчатая диаграмма: дни по типам погоды (Para mim: gráfico de barras com a contagem de dias de cada tipo de tempo)
    counts = count_by_weather(rows)
    fig, ax = plt.subplots()
    ax.bar(list(counts), list(counts.values()))
    save(fig, ax, "Дни по типам погоды", "Тип погоды", "Количество дней", "bar.png")
    
    # Гистограмма: распределение temp_max (Para mim: histograma da temperatura máxima para ver a distribuição)
    fig, ax = plt.subplots()
    ax.hist(column(rows, "temp_max"), bins=20)
    save(fig, ax, "Распределение макс. температуры", "°C", "Количество дней", "histogram.png")

    # Точечная диаграмма: temp_min vs temp_max (Para mim: scatter plot que compara a temperatura mínima com a máxima)
    fig, ax = plt.subplots()
    ax.scatter(column(rows, "temp_min"), column(rows, "temp_max"), s=8)
    save(fig, ax, "Минимальная и максимальная температура", "Мин., °C", "Макс., °C", "scatter.png")

    print("Графики сохранены в папку charts")


if __name__ == "__main__":
    main()
