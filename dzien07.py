from rich import print
import csv 

def ocena(konwersja):
    if konwersja >= 10:
            return "[green]Świetna Kampnaia[/green]"
    elif konwersja >= 5:
            return "[yellow]Kampania OK[/yellow]"
    else:
            return "[red]Kampania Słaba[/red]"

def konwersja_proc(umowy,polaczenia):
      if polaczenia == 0:
        return 0
      else:
        return umowy/polaczenia*100

def ocena_tekst(ocena):
     if ocena >=10:
        return "Świetna Kampania"
     elif ocena >=5:
        return "Kampania OK"
     else:
        return "Kampania Słaba"      


kampanie =[]

with open ("kampanie.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        kampanie.append({
           "nazwa": row["nazwa"],
           "polaczenia": int (row["polaczenia"]),
           "umowy": int(row["umowy"])
        })


najlepsza_nazwa = ""
najlepsza_konw = -1

for k in kampanie:
    konwersja = konwersja_proc(k["umowy"], k["polaczenia"])

    if konwersja > najlepsza_konw:
        najlepsza_konw = konwersja
        najlepsza_nazwa = k["nazwa"]    

    
    print(f"{k['nazwa']}: Konwersja: {konwersja:.1f}% - Ocena: {ocena(konwersja)}")

print(f"Najlepsza kampania: {najlepsza_nazwa} z konwersją {najlepsza_konw:.1f}%")

with open ("raport.csv", "w", encoding="utf-8",newline="") as f:
     pisarz = csv.DictWriter(f, fieldnames=["nazwa","konwersja", "ocena_tekst"])
     pisarz.writeheader()
     for k in kampanie: 
          know = konwersja_proc(k["umowy"], k["polaczenia"])
          pisarz.writerow({"nazwa": k["nazwa"], "konwersja": round(know,1), "ocena_tekst": ocena_tekst(know)}) 