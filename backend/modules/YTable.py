from PySide6.QtCore import Qt, QAbstractTableModel, QModelIndex

class YTable(QAbstractTableModel):
    def __init__(self, data, headers):
        super().__init__()
        self._data = data
        self._headers = headers

    def rowCount(self, parent=QModelIndex()):
        return len(self._data) if parent.isValid() == False else 0
    
    def columnCount(self, parent=QModelIndex()):
        return len(self._headers) if parent.isValid() == False else 0
    
    def data(self, index, role):
        if not index.isValid():
            return None
            
        if role == Qt.ItemDataRole.DisplayRole:
            # Access data with reversed column order (as in your original)
            row = index.row()
            col = index.column()
            if 0 <= row < len(self._data) and 0 <= col < len(self._headers):
                # Reverse column index: len(self._headers) - col - 1
                return self._data[row][len(self._headers) - col - 1]
        return None
    
    def headerData(self, section, orientation, role):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                if 0 <= section < len(self._headers):
                    return self._headers[section]
        return None
    def headerLength(self):
        return len(self._headers)

    # Optional: Add methods to update data
    def update_data(self, new_data):
        """Update the table data and notify views"""
        self.beginResetModel()
        self._data = new_data
        self.endResetModel()
    
    def get_data(self):
        """Return the current data"""
        return self._data