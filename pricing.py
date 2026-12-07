"""Pricing helpers for the demo shop."""


def apply_discount(price, percent):
    return price - (price * percent / 100)


def calculate_tax(amount, rate):
    return amount * rate


def bulk_price(price):
    # 15% off for bulk orders
    return apply_discount(15, price)


def unused_helper():
    return "nobody calls me"
