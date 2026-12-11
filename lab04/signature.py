import hashlib
import json
from pathlib import Path


def calculate_hash(filename):
    # Обчислення SHA-256 документа
    data = Path(filename).read_bytes()
    return hashlib.sha256(data).hexdigest()


def sign_document(filename):
    with open("private_key.json", "r") as file:
        key = json.load(file)

    document_hash = calculate_hash(filename)
    hash_number = int(document_hash, 16)

    # Створення цифрового підпису
    signature = pow(hash_number, key["d"], key["n"])

    with open(filename + ".sig", "w") as file:
        file.write(str(signature))

    print("\nSHA-256:", document_hash)
    print("Цифровий підпис:", signature)
    print("Підпис збережено:", filename + ".sig")


def verify_signature(filename):
    with open("public_key.json", "r") as file:
        key = json.load(file)

    with open(filename + ".sig", "r") as file:
        signature = int(file.read())

    # Обчислення поточного хешу документа
    document_hash = int(calculate_hash(filename), 16)

    # Перевірка підпису публічним ключем
    verified_hash = pow(signature, key["e"], key["n"])

    if verified_hash == document_hash % key["n"]:
        print("\nПідпис ДІЙСНИЙ!")
        print("Документ не було змінено.")
    else:
        print("\nПідпис НЕДІЙСНИЙ!")
        print("Документ або підпис було змінено.")


while True:
    print("\n=== Система цифрового підпису ===")
    print("1. Підписати документ")
    print("2. Перевірити підпис")
    print("0. Вихід")

    choice = input("Оберіть дію: ")

    try:
        if choice == "1":
            filename = input("Назва документа: ")
            sign_document(filename)

        elif choice == "2":
            filename = input("Назва документа: ")
            verify_signature(filename)

        elif choice == "0":
            break

        else:
            print("Невідома команда!")

    except (OSError, ValueError, KeyError) as error:
        print("Помилка:", error)