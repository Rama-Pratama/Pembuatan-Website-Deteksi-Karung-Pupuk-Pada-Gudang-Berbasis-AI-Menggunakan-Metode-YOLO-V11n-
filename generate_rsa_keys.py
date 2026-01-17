import os
import sys
import subprocess

# ==============================
# 1️⃣ Pastikan modul pycryptodome terinstal
# ==============================
try:
    from Crypto.PublicKey import RSA
except ModuleNotFoundError:
    print("⚠️ Modul 'pycryptodome' belum terinstal. Menginstal sekarang...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pycryptodome"])
    from Crypto.PublicKey import RSA
    print("✅ Instalasi berhasil!\n")

# ==============================
# 2️⃣ Membuat folder penyimpanan kunci
# ==============================
key_dir = "keys"
os.makedirs(key_dir, exist_ok=True)

# ==============================
# 3️⃣ Generate RSA key pair (2048-bit)
# ==============================
print("🔐 Membuat pasangan kunci RSA (2048-bit)...")
key = RSA.generate(2048)

private_key_path = os.path.join(key_dir, "private_key.pem")
public_key_path = os.path.join(key_dir, "public_key.pem")

# Simpan private key
with open(private_key_path, "wb") as f:
    f.write(key.export_key())

# Simpan public key
with open(public_key_path, "wb") as f:
    f.write(key.publickey().export_key())

# ==============================
# 4️⃣ Konfirmasi hasil
# ==============================
print(f"✅ Kunci berhasil dibuat!")
print(f"📁 Private Key: {private_key_path}")
print(f"📁 Public Key : {public_key_path}")
print("\n🚀 Selesai! RSA key pair siap digunakan.")
