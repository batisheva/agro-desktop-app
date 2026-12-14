class Material:

    CATEGORIES = ("Семена", "Удобрения", "Средства защиты", "Инвентарь", "Топливо")

    def __init__(self, id, name, category, quantity, unit, price, min_quantity):
        self.id = id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.unit = unit
        self.price = price
        self.min_quantity = min_quantity

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "quantity": self.quantity,
            "unit": self.unit,
            "price": self.price,
            "min_quantity": self.min_quantity,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(
            id=d["id"],
            name=d["name"],
            category=d["category"],
            quantity=d["quantity"],
            unit=d["unit"],
            price=d["price"],
            min_quantity=d["min_quantity"],
        )

    # --- Валидация ---
    @staticmethod
    def validate(name, category, quantity, unit, price, min_quantity):
        errors = []
        if not name or not name.strip():
            errors.append("Название не может быть пустым")
        if category not in Material.CATEGORIES:
            errors.append(f"Категория должна быть одной из: {', '.join(Material.CATEGORIES)}")
        if not isinstance(quantity, (int, float)) or quantity < 0:
            errors.append("Количество должно быть неотрицательным числом")
        if not unit or not unit.strip():
            errors.append("Единица измерения не может быть пустой")
        if not isinstance(price, (int, float)) or price < 0:
            errors.append("Цена должна быть неотрицательным числом")
        if not isinstance(min_quantity, (int, float)) or min_quantity < 0:
            errors.append("Минимальный остаток должен быть неотрицательным числом")
        return errors

    @property
    def total_cost(self):
        return self.quantity * self.price

    @property
    def is_low(self):
        return self.quantity < self.min_quantity

    def __repr__(self):
        return f"<Material #{self.id} {self.name} qty={self.quantity}{self.unit}>"
