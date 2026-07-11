import sqlite3
from db import create_tables

DB_NAME = "mini_hbys.db"

def login():
    print("\n--- GİRİŞ ---")
    username = input("Kullanıcı adı: ")
    password = input("Şifre: ")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT role FROM users WHERE username=? AND password=?",
        (username, password)
    )
    result = cursor.fetchone()
    conn.close()

    if result:
        print("Giriş başarılı ")
        return username, result[0]
    else:
        print("Hatalı kullanıcı adı veya şifre ")
        return None, None

def secretary_menu():
    while True:
        print("\n--- SEKRETER MENÜSÜ ---")
        print("1) Hasta Ekle")
        print("2) Hasta Listele / Ara")
        print("3) Randevu Oluştur")
        print("4) Randevu Listele")
        print("5) Randevu İptal")
        print("0) Çıkış")

        choice = input("Seçim: ")
        if choice == "0":
            break
        else:
            print("Bu özellik birazdan eklenecek ")

def doctor_menu(username):
    while True:
        print(f"\n--- DOKTOR MENÜSÜ ({username}) ---")
        print("1) Randevularımı Görüntüle")
        print("0) Çıkış")

        choice = input("Seçim: ")
        if choice == "0":
            break
        else:
            print("Bu özellik birazdan eklenecek ")

def main():
    create_tables()
    print("Mini HBYS başladı ")

    username, role = login()
    if role == "secretary":
        secretary_menu()
    elif role == "doctor":
        doctor_menu(username)

if __name__ == "__main__":
    main()
