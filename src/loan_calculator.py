"""Калькулятор кредиту (версія ПІСЛЯ виправлень).

Рахує щомісячний ануїтетний платіж, переплату, графік погашення
та попереднє рішення банку щодо видачі кредиту.
"""

MONTHS_IN_YEAR = 12
PERCENT = 100
MIN_AGE = 18
MAX_AGE = 70
MAX_LOAD_RATIO = 0.4
MAX_LOAD_RATIO_WITH_GUARANTOR = 0.5
BAD_HISTORY_MAX_AMOUNT = 10000
BAD_HISTORY_MIN_INCOME = 20000
NO_HISTORY_MAX_AMOUNT = 50000

APPROVED = "Схвалено"
APPROVED_WITH_GUARANTOR = "Схвалено з поручителем"
REJECTED = "Відмовлено"
INVALID_DATA = "Помилка: некоректні дані"


def validate(amount, rate, months):
    """Перевіряє вхідні дані, інакше кидає ValueError."""
    if amount <= 0 or rate < 0 or months <= 0:
        raise ValueError(INVALID_DATA)


def monthly_rate(rate):
    """Переводить річну ставку у % в місячну частку."""
    return rate / PERCENT / MONTHS_IN_YEAR


def calc_payment(amount, rate, months):
    """Щомісячний ануїтетний платіж (з перевіркою ставки 0 %)."""
    validate(amount, rate, months)
    r = monthly_rate(rate)
    if r == 0:
        return amount / months
    growth = (1 + r) ** months
    return amount * r * growth / (growth - 1)


def calc_overpayment(amount, rate, months):
    """Переплата за весь термін кредиту."""
    return calc_payment(amount, rate, months) * months - amount


def build_schedule(amount, rate, months):
    """Графік погашення: (місяць, платіж, відсотки, тіло, залишок)."""
    payment = calc_payment(amount, rate, months)
    r = monthly_rate(rate)
    balance = amount
    rows = []
    for month in range(1, months + 1):
        interest = balance * r
        principal = payment - interest
        balance = max(balance - principal, 0)
        rows.append((month, round(payment, 2), round(interest, 2),
                     round(principal, 2), round(balance, 2)))
    return rows


def print_schedule(rows):
    for row in rows:
        print("Місяць %d: платіж %.2f, відсотки %.2f, тіло %.2f, залишок %.2f" % row)


def save_schedule(rows, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for row in rows:
            file.write("%d;%.2f;%.2f;%.2f;%.2f\n" % row)


def decide_by_history(income, credit_history, amount, months):
    """Рішення залежно від кредитної історії."""
    if credit_history == "good":
        load = amount / months
        if load < income * MAX_LOAD_RATIO:
            return APPROVED
        if load < income * MAX_LOAD_RATIO_WITH_GUARANTOR:
            return APPROVED_WITH_GUARANTOR
        return REJECTED
    if credit_history == "bad":
        if amount < BAD_HISTORY_MAX_AMOUNT and income > BAD_HISTORY_MIN_INCOME:
            return APPROVED_WITH_GUARANTOR
        return REJECTED
    return APPROVED if amount < NO_HISTORY_MAX_AMOUNT else REJECTED


def check_client(age, income, has_job, credit_history, amount, months):
    """Попереднє рішення банку щодо клієнта."""
    if not MIN_AGE <= age <= MAX_AGE or income <= 0 or months <= 0:
        return INVALID_DATA
    if not has_job:
        return REJECTED
    return decide_by_history(income, credit_history, amount, months)


def main():
    try:
        amount = float(input("Сума кредиту: "))
        rate = float(input("Річна ставка, %: "))
        months = int(input("Термін, місяців: "))
        validate(amount, rate, months)
    except ValueError:
        print(INVALID_DATA)
        return

    print("Щомісячний платіж: %.2f" % calc_payment(amount, rate, months))
    print("Переплата: %.2f" % calc_overpayment(amount, rate, months))

    rows = build_schedule(amount, rate, months)
    print_schedule(rows)
    save_schedule(rows, "schedule.csv")

    status = check_client(25, 30000, True, "good", amount, months)
    print("Рішення банку:", status)


if __name__ == "__main__":
    main()
