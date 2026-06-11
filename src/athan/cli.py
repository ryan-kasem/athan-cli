"""Athan CLI entry point."""

import click
from rich.console import Console
from rich.table import Table
from rich import box
from rich.text import Text

from athan.api import get_prayer_times, get_next_prayer

console = Console()

PRAYER_EMOJI = {
    "Fajr": "🌙",
    "Dhuhr": "☀️",
    "Asr": "🌤️",
    "Maghrib": "🌅",
    "Isha": "🌃",
}


@click.command()
@click.option(
    "--location",
    "-l",
    default="San Diego",
    show_default=True,
    help="City to get prayer times for.",
)
@click.option(
    "--country",
    "-c",
    default="US",
    show_default=True,
    help="Country code (e.g. US, GB, PK).",
)
@click.option(
    "--next",
    "-n",
    "next_only",
    is_flag=True,
    default=False,
    help="Show only the next prayer and countdown.",
)
@click.option(
    "--method",
    "-m",
    default=2,
    show_default=True,
    help="Calculation method (2=ISNA, 3=MWL, 4=Makkah, 5=Egypt).",
)
def main(location: str, country: str, next_only: bool, method: int) -> None:
    """
    Athan — Islamic prayer times in your terminal.

    By default shows all 5 prayer times for today.
    Use --next to see only the upcoming prayer.
    """
    try:
        times = get_prayer_times(city=location, country=country, method=method)
    except Exception as e:
        console.print(f"[red]Error fetching prayer times:[/red] {e}")
        raise SystemExit(1)

    next_name, next_time, countdown = get_next_prayer(times)

    if next_only:
        console.print()
        console.print(
            f"  Next prayer: [bold green]{next_name}[/bold green] at [bold]{next_time}[/bold]  [dim]({countdown} away)[/dim]"
        )
        console.print()
        return

    # Full table
    table = Table(
        title=f"Prayer Times — {location}",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan",
        title_style="bold white",
        min_width=36,
    )

    table.add_column("Prayer", style="bold", width=12)
    table.add_column("Time", justify="center", width=8)
    table.add_column("", width=4)

    for prayer, time_str in times.items():
        emoji = PRAYER_EMOJI.get(prayer, "")
        is_next = prayer == next_name

        if is_next:
            row_style = "bold green"
            marker = "◀"
        else:
            row_style = ""
            marker = ""

        table.add_row(
            Text(f"{emoji}  {prayer}", style=row_style),
            Text(time_str, style=row_style),
            Text(marker, style="green"),
        )

    console.print()
    console.print(table)
    console.print(
        f"  [dim]Next:[/dim] [bold green]{next_name}[/bold green] in [bold]{countdown}[/bold]"
    )
    console.print()
