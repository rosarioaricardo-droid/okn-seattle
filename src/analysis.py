import numpy as np

from load_data import ROOT, load_data


def column(rows, name):
    # Tira uma coluna da tabela e transforma o texto em numeros
    return [float(row[name]) for row in rows]


def average(values):
    # Media = soma / quantidade
    return sum(values) / len(values)


def count_by_weather(rows):
    # Conta quantos dias ha de cada tipo de tempo
    counts = {}
    for row in rows:
        counts[row["weather"]] = counts.get(row["weather"], 0) + 1
    return counts


def temp_by_period(rows, start, end):
    # Media de temp_max por ano (0, 4) ou por mes (5, 7) da data AAAA-MM-DD
    groups = {}
    for row in rows:
        key = row["date"][start:end]
        groups.setdefault(key, []).append(float(row["temp_max"]))
    return {key: average(values) for key, values in sorted(groups.items())}


def main():
    rows = load_data()
    counts = count_by_weather(rows)
    top = max(counts, key=counts.get)
    sun = [r for r in rows if r["weather"] == "sun"]
    rain = [r for r in rows if r["weather"] == "rain"]
    # Numero que nao existe no ficheiro: amplitude = maxima - minima
    ranges = [float(r["temp_max"]) - float(r["temp_min"]) for r in rows]

    lines = [
        f"Строк в файле: {len(rows)}",
        f"Сумма осадков: {sum(column(rows, 'precipitation')):.1f} мм",
        f"Самый частый тип погоды: {top} (дней: {counts[top]})",
        f"Дни по типам погоды: {counts}",
    ]
    for year, value in temp_by_period(rows, 0, 4).items():
        lines.append(f"Средняя макс. температура, {year} год: {value:.1f} °C")
    for month, value in temp_by_period(rows, 5, 7).items():
        lines.append(f"Средняя макс. температура, месяц {month}: {value:.1f} °C")
    lines += [
        f"Солнечные дни, средняя макс. температура: {average(column(sun, 'temp_max')):.1f} °C",
        f"Дождливые дни, средняя макс. температура: {average(column(rain, 'temp_max')):.1f} °C",
        f"Средняя суточная амплитуда: {average(ranges):.1f} °C",
    ]

    # ---- NumPy ----
    values = np.array(column(rows, "temp_max"))
    above_average = values[values > values.mean()]
    table = np.array([column(rows, "temp_max"), column(rows, "temp_min")]).T
    lines += [
        f"NumPy, форма массива: {values.shape}",
        f"NumPy, среднее: {values.mean():.1f}, максимум: {values.max():.1f}",
        f"NumPy, значений выше среднего: {len(above_average)}",
        f"NumPy, форма таблицы: {table.shape}",
        f"NumPy, первые три строки:\n{table[:3, :2]}",
    ]

    text = "\n".join(lines)
    print(text)
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "answers.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
