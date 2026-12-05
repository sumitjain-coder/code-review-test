from pricing import apply_discount


def order_summary(price, coupon_percent):
    return apply_discount(price, coupon_percent)
