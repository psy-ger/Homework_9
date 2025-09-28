def calculate_discount(price: float, discount: float) -> float:
    """
    Розраховує кінцеву ціну з урахуванням знижки.
    Якщо знижка більше 100%, повертає 0.
    """
    if discount > 100:
        return 0.0
    return price * (1 - discount / 100)

    # Приклади використання
print(calculate_discount(100, 20))   # 80.0
print(calculate_discount(50, 110))   # 0.0
