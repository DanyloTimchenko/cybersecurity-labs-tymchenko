import hashlib
import json
from math import gcd
from getpass import getpass


def generate_keys(name, birth_date, secret_word):
    # Формування хешу з персональних даних
    data = name + birth_date + secret_word
    private_hash = hashlib.sha256(data.encode("utf-8")).hexdigest()

    # Параметри навчального RSA
    p = 1000000007
    q = 1000000009

    n = p * q
    phi = (p - 1) * (q - 1)

    # Формування приватного показника
    d = int(private_hash, 16) % (phi - 3) + 2

    while gcd(d, phi) != 1:
        d += 1

    # Обчислення публічного показника
    e = pow(d, -1, phi)

    private_key = {"d": d, "n": n}
    public_key = {"e": e, "n": n}

    # Збереження ключів у файлах
    with open("private_key.json", "w") as file:
        json.dump(private_key, file, indent=4)

    with open("public_key.json", "w") as file:
        json.dump(public_key, file, indent=4)

    print("\nКлючі успішно згенеровано!")
    print("Приватний ключ: private_key.json")
    print("Публічний ключ: public_key.json")
    print("\nПублічний ключ:", public_key)


if __name__ == "__main__":
    print("=== Система цифрового підпису ===\n")

    name = input("Введіть ім'я: ")
    birth_date = input("Введіть дату народження: ")
    secret_word = getpass("Введіть секретне слово: ")

    generate_keys(name, birth_date, secret_word)