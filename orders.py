from pricing import apply_discount


def order_summary(price, coupon_percent):
    # Apply coupon discount to order total
    return apply_discount(price, coupon_percent)