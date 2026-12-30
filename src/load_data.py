import csv
from pathlib import Path

# Pasta principal do projecto (um nivel acima de src)
ROOT = Path(__file__).resolve().parent.parent


def load_data(path=ROOT / "data" / "source.csv"):
    # Le a tabela: cada linha (um dia) vira um dicionario
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


if __name__ == "__main__":
    rows = load_data()
    print("Строк в файле:", len(rows))
    print(rows[0])
