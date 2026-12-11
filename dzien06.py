from rich import print
def ocena(konwersja):
    if konwersja >= 10:
            return "[green]Świetna Kampnaia[/green]"
    elif konwersja >= 5:
            return "[yellow]Kampania OK[/yellow]"
    else:
            return "[red]Kampania Słaba[/red]"

kampanie = [
    {"nazwa": "Kampania lotna", "polaczenia": 200, "umowy": 15},
    {"nazwa": "Kampania stacjonarna", "polaczenia": 100, "umowy": 5},
    {"nazwa": "Kampania internetowa", "polaczenia": 300, "umowy": 30},
    {"nazwa": "Kampania mobilna", "polaczenia": 150, "umowy": 10},
    {"nazwa": "Kampania telewizyjna", "polaczenia": 400, "umowy": 20}
]

najlepsza_nazwa = ""
najlepsza_konw = -1

for k in kampanie:
    konwersja = k["umowy"]/k["polaczenia"]*100

    if konwersja > najlepsza_konw:
        najlepsza_konw = konwersja
        najlepsza_nazwa = k["nazwa"]    

    
    print(f"{k['nazwa']}: Konwersja: {konwersja:.1f}% - Ocena: {ocena(konwersja)}")

print(f"Najlepsza kampania: {najlepsza_nazwa} z konwersją {najlepsza_konw:.1f}%")