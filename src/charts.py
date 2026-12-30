import matplotlib.pyplot as plt

from analysis import column, count_by_weather, temp_by_period
from load_data import ROOT, load_data


def save(fig, ax, title, xlabel, ylabel, name):
    # Poe titulo e nomes dos eixos e guarda o grafico
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.savefig(ROOT / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    rows = load_data()
    (ROOT / "charts").mkdir(exist_ok=True)

    months = temp_by_period(rows, 5, 7)
    fig, ax = plt.subplots()
    ax.plot(list(months), list(months.values()), marker="o")
    save(fig, ax, "Температура по месяцам", "Месяц", "Средняя макс., °C", "line.png")

    counts = count_by_weather(rows)
    fig, ax = plt.subplots()
    ax.bar(list(counts), list(counts.values()))
    save(fig, ax, "Дни по типам погоды", "Тип погоды", "Количество дней", "bar.png")

    fig, ax = plt.subplots()
    ax.hist(column(rows, "temp_max"), bins=20)
    save(fig, ax, "Распределение макс. температуры", "°C", "Количество дней", "histogram.png")

    fig, ax = plt.subplots()
    ax.scatter(column(rows, "temp_min"), column(rows, "temp_max"), s=8)
    save(fig, ax, "Минимальная и максимальная температура", "Мин., °C", "Макс., °C", "scatter.png")

    print("Графики сохранены в папку charts")


if __name__ == "__main__":
    main()
