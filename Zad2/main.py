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
