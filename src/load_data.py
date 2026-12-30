import csv
from pathlib import Path

# Папка проекта (на уровень выше src) (Para mim: pasta principal do projeto, um nível acima de src) 
ROOT = Path(__file__).resolve().parent.parent


def load_data(path=ROOT / "data" / "source.csv"):
    # Читает CSV: каждая строка — один день (Para mim: lê a tabela; cada linha do CSV vira um dicionário)
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


if __name__ == "__main__":
    rows = load_data()
    print("Строк в файле:", len(rows))
    print(rows[0])
