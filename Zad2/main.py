from fastapi import FastAPI
from pydantic import BaseModel
import json
from datetime import datetime
import os

app = FastAPI()

def zapisz_dane(nazwa_pliku, nowy_dane):
    os.makedirs("dane", exist_ok=True)
    plik = os.path.join("dane", nazwa_pliku)

    # Wczytaj istniejące dane
    if os.path.exists(plik):
        with open(plik, encoding="utf-8") as f:
            try:
                dane = json.load(f)
            except json.JSONDecodeError:
                dane = []
    else:
        dane = []

    nowy_dane["czas"] = datetime.now().isoformat()
    dane.append(nowy_dane)

    with open(plik, "w", encoding="utf-8") as f:
        json.dump(dane, f, ensure_ascii=False, indent=2)

def odczyt_ostatni(nazwa_pliku):
    plik = os.path.join("dane", nazwa_pliku)
    if not os.path.exists(plik):
        return {"error": "Brak danych"}
    with open(plik, encoding="utf-8") as f:
        dane = json.load(f)
    if not dane:
        return {"error": "Brak zapisanych odczytów"}
    return {"ostatni_odczyt": dane[-1], "wszystkie": dane}

class Temperatura(BaseModel):
    czujnik: str
    wartosc: float
    jednostka: str = "C" 

class Wilgotnosc(BaseModel):
    czujnik: str
    wartosc: float
    jednostka: str = "%"

@app.post("/temperatura")
async def temperatura(dane: Temperatura):
    zapisz_dane("temperatura.json", dane.dict())
    return {"status": "ok", "otrzymano": dane}

@app.post("/wilgotnosc")
async def wilgotnosc(dane: Wilgotnosc):
    zapisz_dane("wilgotnosc.json", dane.dict())
    return {"status": "ok", "otrzymano": dane}


# Gety
@app.get("/status")
async def status():
    return {
        "status": "online",
        "czas": datetime.now().isoformat(),
    }

@app.get("/odczyt/temperatura")
async def odczyt_temperatura():
    return odczyt_ostatni("temperatura.json")

@app.get("/odczyt/wilgotnosc")
async def odczyt_wilgotnosc():
    return odczyt_ostatni("wilgotnosc.json")

@app.get("/odczyt/predkosc_wiatru")
async def odczyt_predkosc_wiatru():
    return odczyt_ostatni("predkosc_wiatru.json")