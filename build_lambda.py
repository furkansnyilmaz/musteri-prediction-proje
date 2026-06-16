import subprocess
import shutil
import os

PACKAGE_DIR = "lambda_package"

if os.path.exists(PACKAGE_DIR):
    shutil.rmtree(PACKAGE_DIR)
os.makedirs(PACKAGE_DIR, exist_ok=True)

print("1. Kütüphaneler indiriliyor")
subprocess.run([
    "pip", "install", "-r", "requirements.txt", 
    "--target", PACKAGE_DIR, 
    "--platform", "manylinux2014_x86_64", 
    "--python-version", "3.12", 
    "--only-binary=:all:"
])

print("\n2. Diyete Sokuluyor (Hassas Temizlik)...")
for root, dirs, files in os.walk(PACKAGE_DIR):
    for dir_name in list(dirs):
        if dir_name == '__pycache__' or dir_name.endswith('.dist-info'):
            shutil.rmtree(os.path.join(root, dir_name), ignore_errors=True)
            dirs.remove(dir_name)

print("\n3. Kod ve Model dosyaları kopyalanıyor...")
shutil.copy("main.py", os.path.join(PACKAGE_DIR, "main.py"))
shutil.copy("churn_model.joblib", os.path.join(PACKAGE_DIR, "churn_model.joblib"))

print("\n4. AWS Lambda için deployment.zip oluşturuluyor...")
shutil.make_archive("deployment", "zip", PACKAGE_DIR)

print("\nBAŞARILI! Sağlıklı ve hafif 'deployment.zip' dosyası hazır.")