from pricing import apply_discount, calculate_tax


def checkout_total(price):
    discounted = apply_discount(price, 10)
    return discounted + calculate_tax(discounted, 0.18)


def preview_total(price):
    return apply_discount(price, 5)
