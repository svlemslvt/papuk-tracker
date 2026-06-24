from rich.table import Table
from rich.console import Console

console = Console()

# Пример данных как у тебя
heroes = [
    {"name": "Anti-Mage", "matches": 3451, "winrate": 0.5117},
    {"name": "Pudge", "matches": 5000, "winrate": 0.49},
]

table = Table(title="Heroes overview")

table.add_column("Hero", style="cyan")
table.add_column("Matches", justify="right")
table.add_column("Winrate", justify="right")

for h in heroes:
    table.add_row(
        h["name"],
        str(h["matches"]),
        f"{h['winrate']*100:.1f}%"
    )

console.print(table)
