from PySide6.QtCore import QObject, Slot, Signal, Property


class WarehouseController(QObject):
    """Мост QML ↔ Python. Всё, что вызывает QML, живёт здесь."""

    materialsChanged = Signal()
    analyticsChanged = Signal()
    movementsChanged = Signal()
    errorOccurred = Signal(str)
    successOccurred = Signal(str)

    def __init__(self, warehouse, analytics, storage, parent=None):
        super().__init__(parent)
        self._warehouse = warehouse
        self._analytics = analytics
        self._storage = storage

    @Property(list, notify=materialsChanged)
    def materials(self):
        return [m.to_dict() for m in self._warehouse.get_all()]

    @Property(list, notify=movementsChanged)
    def movements(self):
        return self._storage.get_movements()

    @Property(dict, notify=analyticsChanged)
    def analytics(self):
        return {
            "total_materials": self._analytics.total_materials(),
            "total_stock_value": round(self._analytics.total_stock_value(), 2),
            "total_quantity": round(self._analytics.total_quantity(), 2),
            "low_stock_count": self._analytics.low_stock_count(),
            "low_stock": self._analytics.low_stock_materials(),
            "by_category": self._analytics.by_category(),
        }

    @Slot(str, str, float, str, float, float)
    def addMaterial(self, name, category, quantity, unit, price, min_quantity):
        try:
            self._warehouse.add_material(name, category, quantity, unit, price, min_quantity)
            self._notify_all()
            self.successOccurred.emit("Материал добавлен")
        except ValueError as e:
            self.errorOccurred.emit(str(e))

    @Slot(int, str, str, float, str, float, float)
    def updateMaterial(self, material_id, name, category, quantity, unit, price, min_quantity):
        try:
            self._warehouse.update_material(material_id, name, category, quantity,
                                            unit, price, min_quantity)
            self._notify_all()
            self.successOccurred.emit("Материал обновлён")
        except ValueError as e:
            self.errorOccurred.emit(str(e))

    @Slot(int)
    def deleteMaterial(self, material_id):
        try:
            self._warehouse.delete_material(material_id)
            self._notify_all()
            self.successOccurred.emit("Материал удалён")
        except ValueError as e:
            self.errorOccurred.emit(str(e))

    @Slot(int, float)
    def receiveMaterial(self, material_id, amount):
        try:
            self._warehouse.receive(material_id, amount)
            self._notify_all()
            self.successOccurred.emit("Поступление выполнено")
        except ValueError as e:
            self.errorOccurred.emit(str(e))

    @Slot(int, float)
    def issueMaterial(self, material_id, amount):
        try:
            self._warehouse.issue(material_id, amount)
            self._notify_all()
            self.successOccurred.emit("Расход выполнен")
        except ValueError as e:
            self.errorOccurred.emit(str(e))

    @Slot(str, str, result=list)
    def searchAndFilter(self, query, category):
        items = self._warehouse.search(query)
        if category not in ("", "Все"):
            items = [m for m in items if m.category == category]
        return [m.to_dict() for m in items]

    # ---------- Обновление ----------
    def _notify_all(self):
        self.materialsChanged.emit()
        self.analyticsChanged.emit()
        self.movementsChanged.emit()
