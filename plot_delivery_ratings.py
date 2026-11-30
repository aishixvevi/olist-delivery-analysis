import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, PercentFormatter


GROUPS = ("Вовремя", "1–2 дня", "3–7 дней", "8+ дней")
TITLE = "Как часто покупатели ставят 1–2 звезды при разной задержке доставки"


def main():
    directory = Path(__file__).resolve().parent
    with (directory / "delivery_rating_summary.csv").open(
        encoding="utf-8-sig", newline=""
    ) as source:
        rates = {
            row["delivery_group"]: float(row["low_rating_pct"])
            for row in csv.DictReader(source)
        }

    values = [rates[group] for group in GROUPS]
    fig, ax = plt.subplots(figsize=(11, 5.5), layout="constrained")
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e4e9ef")
    bars = ax.bar(GROUPS, values, color="#24678a", width=0.58)
    ax.bar_label(
        bars,
        labels=[f"{value:g}%".replace(".", ",") for value in values],
        padding=5,
        fontsize=11,
    )
    ax.set_ylim(0, 100)
    ax.yaxis.set_major_locator(MultipleLocator(20))
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.set_ylabel("Доля заказов с оценкой 1–2 звезды")
    ax.set_title(TITLE, fontsize=15, pad=14)
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(directory / "delivery_ratings.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
