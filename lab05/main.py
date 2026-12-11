import hashlib
import base64


def generate_key(name, email, secret):
    data = f"{name}|{email}|{secret}"
    return hashlib.sha256(data.encode("utf-8")).digest()


def xor_cipher(data, key):
    return bytes(
        byte ^ key[i % len(key)]
        for i, byte in enumerate(data)
    )


def encrypt_message(message, key):
    encrypted = xor_cipher(message.encode("utf-8"), key)
    return base64.b64encode(encrypted).decode("ascii")


def decrypt_message(message, key):
    encrypted = base64.b64decode(message, validate=True)
    decrypted = xor_cipher(encrypted, key)
    return decrypted.decode("utf-8")


def main():
    print("=== Система захищеної електронної пошти ===")

    name = input("Введіть ім'я: ")
    email = input("Введіть електронну адресу: ")
    secret = input("Введіть тестове секретне слово: ")
    shared_secret = input("Введіть спільне секретне слово: ")

    key = generate_key(name, email, secret)

    if shared_secret:
        key = hashlib.sha256(
            shared_secret.encode("utf-8")
        ).digest()
        print("\nСпільний ключ успішно згенеровано!")
    else:
        print("\nПерсональний ключ успішно згенеровано!")

    while True:
        print("\n=== Головне меню ===")
        print("1. Зашифрувати повідомлення")
        print("2. Розшифрувати повідомлення")
        print("0. Вихід")

        choice = input("Оберіть дію: ")

        if choice == "1":
            message = input("Введіть повідомлення: ")
            encrypted = encrypt_message(message, key)

            print("\nЗашифроване повідомлення:")
            print(encrypted)

        elif choice == "2":
            message = input("Введіть зашифроване повідомлення: ")

            try:
                decrypted = decrypt_message(message, key)
                print("\nРозшифроване повідомлення:")
                print(decrypted)
            except (ValueError, UnicodeError):
                print("Помилка розшифрування!")

        elif choice == "0":
            print("Роботу програми завершено.")
            break

        else:
            print("Неправильний пункт меню!")


if __name__ == "__main__":
    main()
