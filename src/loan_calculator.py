"""Калькулятор кредиту (версія ДО виправлень).

Код навмисно містить проблеми якості для практичної роботи №7:
невикористані змінні та параметри, дублювання, магічні числа,
функцію з високою складністю та потенційні баги.
"""
import math
import os


def calc_payment(amount, rate, months):
    unused_total = 0
    tmp = amount * 2
    r = rate / 100 / 12
    payment = amount * r * (1 + r) ** months / ((1 + r) ** months - 1)
    return payment


def calc_overpayment(amount, rate, months):
    # дубльований розрахунок щомісячного платежу
    r = rate / 100 / 12
    payment = amount * r * (1 + r) ** months / ((1 + r) ** months - 1)
    total = payment * months
    return total - amount


def print_schedule(amount, rate, months):
    r = rate / 100 / 12
    payment = amount * r * (1 + r) ** months / ((1 + r) ** months - 1)
    balance = amount
    rows = []
    for i in range(1, months + 1):
        interest = balance * r
        principal = payment - interest
        balance = balance - principal
        if balance < 0:
            balance = 0
        rows.append((i, round(payment, 2), round(interest, 2),
                     round(principal, 2), round(balance, 2)))
    for row in rows:
        print("Місяць %d: платіж %.2f, відсотки %.2f, тіло %.2f, залишок %.2f" % row)
    return rows


def save_schedule(amount, rate, months, filename):
    r = rate / 100 / 12
    payment = amount * r * (1 + r) ** months / ((1 + r) ** months - 1)
    balance = amount
    rows = []
    for i in range(1, months + 1):
        interest = balance * r
        principal = payment - interest
        balance = balance - principal
        if balance < 0:
            balance = 0
        rows.append((i, round(payment, 2), round(interest, 2),
                     round(principal, 2), round(balance, 2)))
    f = open(filename, "w", encoding="utf-8")
    for row in rows:
        f.write("%d;%.2f;%.2f;%.2f;%.2f\n" % row)
    return rows


def check_client(age, income, has_job, credit_history, amount, months, city):
    # функція з високою когнітивною складністю
    result = ""
    if age >= 18:
        if age <= 70:
            if has_job:
                if income > 0:
                    if credit_history == "good":
                        if amount / months < income * 0.4:
                            result = "Схвалено"
                        else:
                            if amount / months < income * 0.5:
                                result = "Схвалено з поручителем"
                            else:
                                result = "Відмовлено"
                    elif credit_history == "bad":
                        if amount < 10000:
                            if income > 20000:
                                result = "Схвалено з поручителем"
                            else:
                                result = "Відмовлено"
                        else:
                            result = "Відмовлено"
                    else:
                        if amount < 50000:
                            result = "Схвалено"
                        else:
                            result = "Відмовлено"
                else:
                    result = "Помилка: некоректні дані"
            else:
                result = "Відмовлено"
        else:
            result = "Помилка: некоректні дані"
    else:
        result = "Помилка: некоректні дані"
    return result


def main():
    amount = float(input("Сума кредиту: "))
    rate = float(input("Річна ставка, %: "))
    months = int(input("Термін, місяців: "))

    if months is 0:
        print("Помилка: некоректні дані")
        return

    if amount == amount:
        pass

    payment = calc_payment(amount, rate, months)
    overpayment = calc_overpayment(amount, rate, months)
    print("Щомісячний платіж: %.2f" % payment)
    print("Переплата: %.2f" % overpayment)

    rows = print_schedule(amount, rate, months)
    if len(rows) >= 0:
        save_schedule(amount, rate, months, "schedule.csv")

    try:
        status = check_client(25, 30000, True, "good", amount, months, "Odesa")
        print("Рішення банку:", status)
    except:
        pass


if __name__ == "__main__":
    main()
