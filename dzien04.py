from rich import print

konwersje = [12.0, 7.5, 3.2, 9.8, 5.1]
swietne = 0
ok = 0
slabe = 0


for k in konwersje:
    if k>=10:
        swietne += 1
        print(f"{k}% - [green]Świetna Kampania[/green]")
    elif k>=5: 
        ok += 1
        print(f"{k}% - [yellow]Kampania OK[/yellow]")
    else:
        slabe += 1
        print(f"{k}% - [red]Kampania Słaba[/red]")
print(f"Kampanii: {len(konwersje)}, najlepsza konwersja: {max(konwersje)}%")
print(f"Świetnych kampanii:  {swietne} z {len(konwersje)}") 
print(f"Średnia konwersji: {sum(konwersje)/len(konwersje):.1f}%")
print(f"Świetnych Kampanii: {swietne}|, Kampanii OK: {ok}|, Słabych kampanii: {slabe}")
print(f"Najsłabsza kampania: {min(konwersje)}")