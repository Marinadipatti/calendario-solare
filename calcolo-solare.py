
from datetime import date, timedelta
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

# Settimana di verifica
inizio = date(2027, 10, 30)

def orario(valore):
    return (valore + timedelta(seconds=30)).strftime("%H:%M")

print("CALENDARIO SOLARE - MARINA DI PATTI")
print("Dal 30/10/2027 al 05/11/2027")
print()
print("Data        Alba   Zenith  Tramonto  Ore di luce")
print("-" * 52)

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

    print(
        f"{giorno:%d/%m/%Y}  "
        f"{orario(alba)}  "
        f"{orario(zenith)}   "
        f"{orario(tramonto)}     "
        f"{durata}"
    )

print()
print("Calcoli astronomici: Astral")
