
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
    "Domenica", "Lunedi", "Martedi",
    "Mercoledi", "Giovedi", "Venerdi", "Sabato"
]

def orario(valore):
    return (valore + timedelta(seconds=30)).strftime("%H:%M")

print("CALENDARIO SOLARE - MARINA DI PATTI")
print(f"Dal {inizio:%d/%m/%Y} al {fine:%d/%m/%Y}")
print()
print("Giorno      Data        Alba   Zenith  Tramonto  Ore di luce  Regime")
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

    print(
        f"{giorni[i]:12}"
        f"{giorno:%d/%m/%Y}  "
        f"{orario(alba)}  "
        f"{orario(zenith)}   "
        f"{orario(tramonto)}     "
        f"{durata}        "
        f"{regime}"
    )

print()
print("Calcoli astronomici: Astral")
print("marinadipatti.it")
