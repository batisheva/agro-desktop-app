class AnalyticsService:

    def __init__(self, storage):
        self.storage = storage

    def total_materials(self):
        return len(self.storage.get_all())

    def total_stock_value(self):
        return sum(m["quantity"] * m["price"] for m in self.storage.get_all())

    def total_quantity(self):
        return sum(m["quantity"] for m in self.storage.get_all())

    def low_stock_materials(self):
        return [m for m in self.storage.get_all() if m["quantity"] < m["min_quantity"]]

    def low_stock_count(self):
        return len(self.low_stock_materials())

    def by_category(self):
        res = {}
        for m in self.storage.get_all():
            cat = m["category"]
            res.setdefault(cat, {"count": 0, "value": 0.0})
            res[cat]["count"] += 1
            res[cat]["value"] += m["quantity"] * m["price"]
        return res

    def movements_summary(self):
        movements = self.storage.get_movements()
        in_total = sum(m["amount"] for m in movements if m["kind"] == "in")
        out_total = sum(m["amount"] for m in movements if m["kind"] == "out")
        return {"in": in_total, "out": out_total, "count": len(movements)}
