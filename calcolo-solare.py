
import json
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from astral import LocationInfo
from astral.sun import sun

# Coordinate Marina di Patti
localita = LocationInfo(
    "Marina di Patti",
    "Italia",
    "Europe/Rome",
    38.1546565,
    14.9657786
)

fuso = ZoneInfo("Europe/Rome")

# Individuazione automatica della settimana
oggi = datetime.now(fuso).date()
inizio = oggi - timedelta(days=(oggi.weekday() + 1) % 7)
fine = inizio + timedelta(days=6)

giorni = [
    "DOM", "LUN", "MAR", "MER",
    "GIO", "VEN", "SAB"
]

mesi = [
    "gennaio", "febbraio", "marzo",
    "aprile", "maggio", "giugno",
    "luglio", "agosto", "settembre",
    "ottobre", "novembre", "dicembre"
]

mesi_brevi = [
    "Gen", "Feb", "Mar", "Apr",
    "Mag", "Giu", "Lug", "Ago",
    "Set", "Ott", "Nov", "Dic"
]

def orario(valore):
    return (valore + timedelta(seconds=30)).strftime("%H:%M")

# Intestazione automatica
if inizio.year != fine.year:
    periodo = (
        f"Dal {inizio.day} {mesi[inizio.month - 1]} "
        f"{inizio.year} al {fine.day} "
        f"{mesi[fine.month - 1]} {fine.year}"
    )
elif inizio.month != fine.month:
    periodo = (
        f"Dal {inizio.day} {mesi[inizio.month - 1]} "
        f"al {fine.day} {mesi[fine.month - 1]} {fine.year}"
    )
else:
    periodo = (
        f"Dal {inizio.day} al {fine.day} "
        f"{mesi[fine.month - 1]} {fine.year}"
    )

calendario = {
    "periodo": periodo,
    "regime": "",
    "giorni": []
}

regimi = []

print("CALENDARIO SOLARE - MARINA DI PATTI")
print(periodo)
print()
print("Giorno  Data        Alba   Zenith  Tramonto  Ore di luce  Regime")
print("-" * 85)

for i in range(7):
    giorno = inizio + timedelta(days=i)

    dati = sun(
        localita.observer,
        date=giorno,
        tzinfo=fuso
    )

    alba = dati["sunrise"]
    zenith = dati["noon"]
    tramonto = dati["sunset"]

    minuti = round((tramonto - alba).total_seconds() / 60)
    durata = f"{minuti // 60:02d}:{minuti % 60:02d}"

    regime = "ORA LEGALE" if zenith.dst() else "ORA SOLARE"

    regimi.append(regime)

    calendario["giorni"].append({
        "nome": giorni[i],
        "data": f"{giorno.day:02d} {mesi_brevi[giorno.month - 1]}",
        "alba": orario(alba),
        "zenith": orario(zenith),
        "tramonto": orario(tramonto),
        "luce": durata,
        "regime": regime
    })

    print(
        f"{giorni[i]:8}"
        f"{giorno:%d/%m/%Y}  "
        f"{orario(alba)}  "
        f"{orario(zenith)}   "
        f"{orario(tramonto)}     "
        f"{durata}        "
        f"{regime}"
    )

if len(set(regimi)) == 1:
    calendario["regime"] = regimi[0]
else:
    calendario["regime"] = "CAMBIO ORA"

# Generazione del file JSON
with open("calendario-solare.json", "w", encoding="utf-8") as file:
    json.dump(
        calendario,
        file,
        ensure_ascii=False,
        indent=4
    )

print()
print("File calendario-solare.json generato correttamente")
print("Calcoli astronomici: Astral")
print("marinadipatti.it")
