def final_total(price, qty, discount):
    if discount < 0 or discount > 100:
        raise ValueError("invalid discount")

    subtotal = price * qty
    discounted_price = subtotal * (1 - discount / 100)

    if subtotal < 50_000:
        shipping_fee = 3_000
    else:
        shipping_fee = 0

    return discounted_price + shipping_fee


def subtotal(price, quantity):
    return price * quantity
