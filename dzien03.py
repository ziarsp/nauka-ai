from rich import print


nazwa = input ("Nazwa Kampanii: ")
polaczenia = int(input("Liczba połączeń: "))
umowy = int(input("Liczba umów: "))
konwersja = umowy/polaczenia*100

if konwersja >= 10:
    Ocena = "[green]Świetna Kampnaia[/green]"
elif konwersja >= 5:
    Ocena = "[yellow]Kampania OK[/yellow]"
else:
    Ocena = "[red]Kampania Słaba[/red]"

print(f"{nazwa}: Konwersja: {konwersja:.1f}% - Ocena: {Ocena}")


