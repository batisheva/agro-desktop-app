import sys
from pathlib import Path

from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

from src.storage.database import Database
from src.services.warehouse import WarehouseService
from src.services.analytics import AnalyticsService
from src.controllers.warehouse_controller import WarehouseController


def main():
    app = QGuiApplication(sys.argv)

    db = Database("data/warehouse.db")
    db.seed_if_empty()

    warehouse = WarehouseService(db)
    analytics = AnalyticsService(db)
    controller = WarehouseController(warehouse, analytics, db)

    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("warehouseController", controller)
    engine.rootContext().setContextProperty("analyticsController", controller)

    qml_path = Path(__file__).parent / "qml" / "Main.qml"
    engine.load(str(qml_path))
    if not engine.rootObjects():
        sys.exit(1)

    exit_code = app.exec()
    db.close()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
