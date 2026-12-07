"""Pricing helpers for the demo shop."""


def apply_discount(price, percent):
    return price - (price * percent / 100)


def calculate_tax(amount, rate):
    return amount * rate


def bulk_price(price):
    # 15% off for bulk orders
    return apply_discount(price, 15)


def unused_helper():
    return "nobody calls me"


def run(a, b):
    pass