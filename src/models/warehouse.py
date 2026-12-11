from src.models.material import Material


class WarehouseService:
    """
    Бизнес-логика склада. Работает через storage (database.py).
    Методы add/get_all/get_by_id/update/delete — согласованы с участником БД.
    """

    def __init__(self, storage):
        self.storage = storage

    # ---------- CRUD ----------
    def add_material(self, name, category, quantity, unit, price, min_quantity):
        errors = Material.validate(name, category, quantity, unit, price, min_quantity)
        if errors:
            raise ValueError("; ".join(errors))
        return self.storage.add(name, category, quantity, unit, price, min_quantity)

    def get_all(self):
        return [Material.from_dict(d) for d in self.storage.get_all()]

    def get_by_id(self, material_id):
        d = self.storage.get_by_id(material_id)
        return Material.from_dict(d) if d else None

    def update_material(self, material_id, name, category, quantity, unit, price, min_quantity):
        errors = Material.validate(name, category, quantity, unit, price, min_quantity)
        if errors:
            raise ValueError("; ".join(errors))
        if not self.storage.get_by_id(material_id):
            raise ValueError(f"Материал с ID {material_id} не найден")
        return self.storage.update(material_id, name, category, quantity, unit, price, min_quantity)

    def delete_material(self, material_id):
        if not self.storage.get_by_id(material_id):
            raise ValueError(f"Материал с ID {material_id} не найден")
        return self.storage.delete(material_id)

    # ---------- Поиск и фильтрация ----------
    def search(self, query):
        q = (query or "").strip().lower()
        if not q:
            return self.get_all()
        return [m for m in self.get_all() if q in m.name.lower()]

    def filter_by_category(self, category):
        if category in ("", "Все"):
            return self.get_all()
        return [m for m in self.get_all() if m.category == category]

    # ---------- Поступление и расход ----------
    def receive(self, material_id, amount):
        if amount <= 0:
            raise ValueError("Количество поступления должно быть больше нуля")
        m = self.get_by_id(material_id)
        if not m:
            raise ValueError(f"Материал с ID {material_id} не найден")
        new_qty = m.quantity + amount
        self.storage.update(m.id, m.name, m.category, new_qty, m.unit, m.price, m.min_quantity)
        self.storage.add_movement(material_id, "in", amount)
        return new_qty

    def issue(self, material_id, amount):
        if amount <= 0:
            raise ValueError("Количество расхода должно быть больше нуля")
        m = self.get_by_id(material_id)
        if not m:
            raise ValueError(f"Материал с ID {material_id} не найден")
        if amount > m.quantity:
            raise ValueError(f"Недостаточно на складе: есть {m.quantity}, требуется {amount}")
        new_qty = m.quantity - amount
        self.storage.update(m.id, m.name, m.category, new_qty, m.unit, m.price, m.min_quantity)
        self.storage.add_movement(material_id, "out", amount)
        return new_qty

    # ---------- Аналитика (лёгкая, для удобства) ----------
    def low_stock(self):
        return [m for m in self.get_all() if m.is_low]
