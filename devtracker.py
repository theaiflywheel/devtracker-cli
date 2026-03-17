from rich.console import Console
import datetime

console = Console()
LOG_FILE = "logs.txt"

def add_log():
    today = str(datetime.date.today())
    work = input("What did you code today? ")

    with open(LOG_FILE, "a") as f:
        f.write(f"{today} - {work}\n")

    console.print("[bold green]✅ Logged successfully![/bold green]")

def view_logs():
    try:
        with open(LOG_FILE, "r") as f:
            console.print("[yellow]\n📜 Your Logs:\n[/yellow]")
            console.print(f.read())
    except FileNotFoundError:
        console.print("[red]No logs yet.[/red]")

def show_streak():
    try:
        with open(LOG_FILE, "r") as f:
            dates = [line.split(" - ")[0] for line in f.readlines()]

        dates = sorted(set(dates))
        streak = 1

        for i in range(len(dates)-1, 0, -1):
            d1 = datetime.date.fromisoformat(dates[i])
            d2 = datetime.date.fromisoformat(dates[i-1])

            if (d1 - d2).days == 1:
                streak += 1
            else:
                break

        console.print(f"[bold magenta]🔥 Current Streak: {streak} days[/bold magenta]")

    except:
        console.print("[red]Not enough data yet.[/red]")

def main():
    while True:
        console.print("\n[bold green]🔥 DevTracker CLI[/bold green]")
        console.print("[cyan]1.[/cyan] Add today's work")
        console.print("[cyan]2.[/cyan] View logs")
        console.print("[cyan]3.[/cyan] Show streak")
        console.print("[cyan]4.[/cyan] Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_log()
        elif choice == "2":
            view_logs()
        elif choice == "3":
            show_streak()
        elif choice == "4":
            break
        else:
            console.print("[red]Invalid choice[/red]")

main()
