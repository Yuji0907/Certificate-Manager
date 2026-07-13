from db.data_base import Database

from PySide6.QtCore import QObject, Signal, Property

class Statistics(QObject):
    def __init__(self):
        super().__init__()
        self._candidatesCount =0
        self._punishedCount =0

        self._statisticsData = {
            "candidatesCount": self._candidatesCount,
            "punishedCount": self._punishedCount
        }
    @Property(list, notify=lambda: None)  # PySide6 uses Property instead of pyqtProperty
    def statisticsData(self):
        return self._statisticsData