def mango(quantity, price):
    free_mangoes = quantity // 3
    paid_mangoes = quantity - free_mangoes
    return paid_mangoes * price