# create_dek_for_gudang.py
from app import app, db, Gudang
from Crypto.Random import get_random_bytes
from utils.encryption import load_rsa_public, rsa_wrap_key

RSA_PUBLIC_KEY_PATH = "keys/public_key.pem"

def run(gudang_id: int):
    with app.app_context():
        g = Gudang.query.get(gudang_id)
        if not g:
            print("Gudang not found")
            return
        pub = load_rsa_public(RSA_PUBLIC_KEY_PATH)
        dek = get_random_bytes(32)
        enc_dek = rsa_wrap_key(dek, pub)
        g.dek_encrypted = enc_dek
        g.dek_version = (g.dek_version or 0) + 1
        db.session.commit()
        print(f"DEK generated & saved for gudang {g.nama_gudang} (id={g.id_gudang}).")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python create_dek_for_gudang.py <id_gudang>")
    else:
        run(int(sys.argv[1]))