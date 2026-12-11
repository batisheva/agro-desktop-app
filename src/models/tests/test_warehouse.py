import unittest
from src.models.material import Material


class FakeStorage:
    """Заглушка хранилища для тестов логики без БД."""
    def __init__(self):
        self.items = {}
        self.next_id = 1
        self.movements = []

    def add(self, name, category, quantity, unit, price, min_quantity):
        mid = self.next_id
        self.next_id += 1
        self.items[mid] = {
            "id": mid, "name": name, "category": category, "quantity": quantity,
            "unit": unit, "price": price, "min_quantity": min_quantity,
        }
        return mid

    def get_all(self):
        return list(self.items.values())

    def get_by_id(self, mid):
        return self.items.get(mid)

    def update(self, mid, name, category, quantity, unit, price, min_quantity):
        self.items[mid] = {
            "id": mid, "name": name, "category": category, "quantity": quantity,
            "unit": unit, "price": price, "min_quantity": min_quantity,
        }
        return True

    def delete(self, mid):
        self.items.pop(mid, None)
        return True

    def add_movement(self, mid, kind, amount):
        self.movements.append((mid, kind, amount))


class TestMaterialValidation(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(Material.validate("Семена", "Семена", 10, "кг", 100, 5), [])

    def test_empty_name(self):
        self.assertTrue(Material.validate("", "Семена", 10, "кг", 100, 5))

    def test_negative_qty(self):
        self.assertTrue(Material.validate("A", "Семена", -1, "кг", 100, 5))

    def test_bad_category(self):
        self.assertTrue(Material.validate("A", "Что-то", 10, "кг", 100, 5))


class TestWarehouseService(unittest.TestCase):
    def setUp(self):
        from src.services.warehouse import WarehouseService
        self.storage = FakeStorage()
        self.svc = WarehouseService(self.storage)

    def test_add_and_get(self):
        mid = self.svc.add_material("Семена пшеницы", "Семена", 100, "кг", 50, 20)
        self.assertEqual(mid, 1)
        m = self.svc.get_by_id(1)
        self.assertEqual(m.name, "Семена пшеницы")

    def test_add_invalid(self):
        with self.assertRaises(ValueError):
            self.svc.add_material("", "Семена", 100, "кг", 50, 20)

    def test_receive(self):
        self.svc.add_material("A", "Семена", 100, "кг", 50, 20)
        new_qty = self.svc.receive(1, 50)
        self.assertEqual(new_qty, 150)
        self.assertEqual(self.storage.movements[-1], (1, "in", 50))

    def test_issue_ok(self):
        self.svc.add_material("A", "Семена", 100, "кг", 50, 20)
        new_qty = self.svc.issue(1, 30)
        self.assertEqual(new_qty, 70)

    def test_issue_too_much(self):
        self.svc.add_material("A", "Семена", 10, "кг", 50, 20)
        with self.assertRaises(ValueError):
            self.svc.issue(1, 100)

    def test_search(self):
        self.svc.add_material("Семена пшеницы", "Семена", 100, "кг", 50, 20)
        self.svc.add_material("Удобрение", "Удобрения", 100, "кг", 50, 20)
        res = self.svc.search("пшен")
        self.assertEqual(len(res), 1)

    def test_low_stock(self):
        self.svc.add_material("A", "Семена", 5, "кг", 50, 20)
        self.svc.add_material("B", "Семена", 100, "кг", 50, 20)
        self.assertEqual(len(self.svc.low_stock()), 1)


if __name__ == "__main__":
    unittest.main()
