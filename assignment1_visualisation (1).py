"""
4PAM2024 Data Science Lab 1 - Assignment 1: Visualisation
Student: Anto Styiro
"""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv"
OUTPUT_DIR = Path("output_figures")

def load_data(url: str = DATA_URL) -> pd.DataFrame:
    """Read the dataset from the given CSV URL into a pandas DataFrame."""
    return pd.read_csv(url)

def create_line_plot(data: pd.DataFrame, countries: list[str], output_path: Path) -> None:
    """Create a multiple-line plot showing life expectancy over time for selected countries."""
    filtered = data[data["country"].isin(countries)]
    pivot = filtered.pivot(index="year", columns="country", values="lifeExp")
    plt.figure(figsize=(9, 5.4))
    for country in countries:
        plt.plot(pivot.index, pivot[country], marker="o", linewidth=2, label=country)
    plt.title("Life Expectancy Over Time for Selected Countries (1952-2007)")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy (years)")
    plt.grid(True, alpha=0.25)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=220, bbox_inches="tight")
    plt.close()

def create_bar_chart(data: pd.DataFrame, year: int, output_path: Path) -> None:
    """Create a horizontal bar chart showing the ten most populous countries in a chosen year."""
    filtered = data[data["year"] == year].nlargest(10, "pop").sort_values("pop", ascending=True)
    plt.figure(figsize=(9, 5.8))
    plt.barh(filtered["country"], filtered["pop"] / 1_000_000)
    plt.title(f"Top 10 Most Populous Countries in {year}")
    plt.xlabel("Population (millions)")
    plt.ylabel("Country")
    plt.tight_layout()
    plt.savefig(output_path, dpi=220, bbox_inches="tight")
    plt.close()

def create_scatter_plot(data: pd.DataFrame, year: int, output_path: Path) -> None:
    """Create a scatter plot comparing GDP per capita and life expectancy in a chosen year."""
    filtered = data[data["year"] == year]
    plt.figure(figsize=(9, 5.8))
    plt.scatter(filtered["gdpPercap"], filtered["lifeExp"], alpha=0.75)
    plt.title(f"GDP per Capita vs Life Expectancy in {year}")
    plt.xlabel("GDP per capita (US$)")
    plt.ylabel("Life expectancy (years)")
    plt.grid(True, alpha=0.2)
    plt.tight_layout()
    plt.savefig(output_path, dpi=220, bbox_inches="tight")
    plt.close()

def main() -> None:
    """Load the data and generate all required visualisations."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    data = load_data()
    create_line_plot(data, ["India", "China", "United Kingdom", "United States"], OUTPUT_DIR / "figure1_line_plot.png")
    create_bar_chart(data, 2007, OUTPUT_DIR / "figure2_bar_chart.png")
    create_scatter_plot(data, 2007, OUTPUT_DIR / "figure3_scatter_plot.png")

if __name__ == "__main__":
    main()
