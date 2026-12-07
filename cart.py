from pricing import apply_discount, compute_tax


def checkout_total(price):
    discounted = apply_discount(price, 10)
    return discounted + compute_tax(discounted, 0.18)


def preview_total(price):
    return apply_discount(price, 5)
