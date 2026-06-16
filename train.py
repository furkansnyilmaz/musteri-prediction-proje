import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = {
    'giris_sayisi': [10, 2, 15, 1, 20, 3, 8, 1],
    'sepette_kalan_urun': [0, 3, 1, 5, 0, 4, 1, 6],
    'destek_talebi': [0, 2, 1, 4, 0, 3, 0, 5],
    'harcama_tutari': [500.0, 50.0, 800.0, 20.0, 1200.0, 30.0, 400.0, 10.0],
    'churn_mi': [0, 1, 0, 1, 0, 1, 0, 1] # 1: Sistemi Terk Etti, 0: Sadık Müşteri
}
df = pd.DataFrame(data)

X = df.drop('churn_mi', axis=1)
y = df['churn_mi']

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

joblib.dump(model, 'churn_model.joblib')
print("Model başarıyla eğitildi ve 'churn_model.joblib' olarak kaydedildi!")