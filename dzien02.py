from rich import print

Nazwa_kampanii = "Hermes" 
polaczenia = 100
umowy  = 25 

print(f" [bold blue]Na kampanii {Nazwa_kampanii}[/bold blue]: została wykonana liczba: {polaczenia} połączeń, i utworzono z tego {umowy} umów. Konwersja [green]{umowy/polaczenia*100:.1f}%[/green]")
