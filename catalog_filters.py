"""Дополнительная фильтрация каталога по категории и диапазону цены."""

def filter_products(products, category=None, min_price=0, max_price=None):
    result = []
    for product in products:
        if category and product.get("category") != category:
            continue
        price = product.get("price", 0)
        if price < min_price:
            continue
        if max_price is not None and price > max_price:
            continue
        result.append(product)
    return result

# Пример: filter_products(PRODUCTS, category="Дом", max_price=1500)
