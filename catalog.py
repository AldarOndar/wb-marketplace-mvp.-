"""Демонстрационный каталог учебного маркетплейса."""

PRODUCTS = [
    {"id": 1, "name": "Рюкзак городской", "category": "Аксессуары", "price": 2490},
    {"id": 2, "name": "Бутылка для воды", "category": "Дом", "price": 690},
    {"id": 3, "name": "Футболка базовая", "category": "Одежда", "price": 1190},
    {"id": 4, "name": "Наушники беспроводные", "category": "Электроника", "price": 3990},
]

def search_products(query: str):
    """Ищет товары по фрагменту названия без учета регистра."""
    query = query.strip().casefold()
    return [item for item in PRODUCTS if query in item["name"].casefold()]

def filter_by_price(products, max_price: int):
    """Возвращает товары не дороже указанной суммы."""
    return [item for item in products if item["price"] <= max_price]

if __name__ == "__main__":
    print("Все товары:", PRODUCTS)
    print("Поиск по слову 'рюкзак':", search_products("рюкзак"))
    print("До 1500 рублей:", filter_by_price(PRODUCTS, 1500))
