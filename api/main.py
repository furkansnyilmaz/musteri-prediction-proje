from fastapi import FastAPI
from pydantic import BaseModel
from mangum import Mangum
import joblib
import sqlite3
import os

app = FastAPI(title="Akıllı Veri Analitiği - Churn API")

model = joblib.load('churn_model.joblib')

if os.environ.get("AWS_EXECUTION_ENV"):
    DB_PATH = '/tmp/model_logs.db'
else:
    DB_PATH = 'model_logs.db'

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS predictions 
    (giris INTEGER, sepet INTEGER, destek INTEGER, harcama REAL, sonuc INTEGER)
''')
conn.commit()

class MusteriVerisi(BaseModel):
    giris_sayisi: int
    sepette_kalan_urun: int
    destek_talebi: int
    harcama_tutari: float

@app.post("/predict")
def churn_tahmin_et(veri: MusteriVerisi):
    features = [[
        veri.giris_sayisi, 
        veri.sepette_kalan_urun, 
        veri.destek_talebi, 
        veri.harcama_tutari
    ]]
    
    tahmin_sonucu = int(model.predict(features)[0])
    
    cursor.execute("INSERT INTO predictions VALUES (?, ?, ?, ?, ?)", 
                   (veri.giris_sayisi, veri.sepette_kalan_urun, veri.destek_talebi, veri.harcama_tutari, tahmin_sonucu))
    conn.commit()

    durum = "Riskli: Müşteri sistemi terk edebilir!" if tahmin_sonucu == 1 else "Güvenli: Sadık müşteri."
    
    return {
        "churn_tahmini": tahmin_sonucu,
        "mesaj": durum
    }

handler = Mangum(app)