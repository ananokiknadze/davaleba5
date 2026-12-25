# 1. ფაქტორიალი
def factorial_task():
    text = input("შეიყვანეთ მთელი არაუარყოფითი რიცხვი: ").strip()

    if not text.isdecimal():
        print("შეცდომა: უნდა შეიყვანოთ მთელი არაუარყოფითი რიცხვი.")
    else:
        number = int(text)
        factorial = 1

        for i in range(2, number + 1):
            factorial *= i

        print(f"{number}-ის ფაქტორიალი არის {factorial}")


# 2. გამრავლების ტაბულა
def multiplication_table():
    for i in range(1, 10):
        for j in range(1, 10):
            print(f"{i} * {j} = {i * j}")
        print()  # ცარიელი ხაზი ჯგუფებს შორის


# 3. გადახდის აპარატი
def payment_machine():
    PRICE = 50
    VALID_NOTES = ("5", "10", "20")

    remaining = PRICE
    print(f"გადასახადი თანხა: {PRICE} ლარი")

    while remaining > 0:
        note = input("მოათავსეთ კუპიურა (5, 10 ან 20): ").strip()

        if note not in VALID_NOTES:
            print("არავალიდური კუპიურა. გთხოვთ, შეიტანოთ ვალიდური კუპიურა.")
            continue

        remaining -= int(note)

        if remaining > 0:
            print(f"დარჩენილია გადასახდელი: {remaining} ლარი")

    print("გადასახადი სრულად გადახდილია.")

    if remaining < 0:
        print(f"თქვენ გეკუთვნით {-remaining} ლარი ხურდა.")
    else:
        print("ხურდა არ გეკუთვნით.")


print("\n--- 1. ფაქტორიალი ---")
factorial_task()
print("\n--- 2. გამრავლების ტაბულა ---")
multiplication_table()
print("\n--- 3. გადახდის აპარატი ---")
payment_machine()
