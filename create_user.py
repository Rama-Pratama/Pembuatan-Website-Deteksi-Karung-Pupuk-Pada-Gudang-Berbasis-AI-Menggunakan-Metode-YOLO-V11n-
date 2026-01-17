from app import app, db, User, Gudang

def create_user(username, password, role, nama_gudang, lokasi, kapasitas):
    with app.app_context():
        # 🔍 Cek apakah username sudah ada
        if User.query.filter_by(username=username).first():
            print("❌ Username sudah ada!")
            return

        # 🧩 Buat user baru dengan role
        new_user = User(
            username=username,
            role=role  # ← Tambahkan kolom role
        )
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        # 🏭 Jika role = 'operator', buat gudang untuk user tsb
        if role.lower() == "operator":
            new_gudang = Gudang(
                nama_gudang=nama_gudang,
                lokasi=lokasi,
                kapasitas=kapasitas,
                id_user=new_user.id_user
            )
            db.session.add(new_gudang)
            db.session.commit()
            print(f"✅ User '{username}' (role: {role}) berhasil dibuat dengan gudang '{nama_gudang}'.")
        else:
            print(f"✅ User '{username}' (role: {role}) berhasil dibuat tanpa gudang.")

if __name__ == "__main__":
    print("🧑‍💼 Tambah User Baru")
    username = input("Masukkan username baru: ")
    password = input("Masukkan password: ")
    role = input("Masukkan role (Admin/Operator): ")

    nama_gudang, lokasi, kapasitas = None, None, None

    if role.lower() == "operator":
        nama_gudang = input("Masukkan nama gudang: ")
        lokasi = input("Masukkan lokasi gudang: ")
        kapasitas = int(input("Masukkan kapasitas gudang: "))

    create_user(username, password, role, nama_gudang, lokasi, kapasitas)
