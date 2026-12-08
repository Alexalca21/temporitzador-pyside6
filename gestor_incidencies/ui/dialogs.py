from __future__ import annotations

from PySide6.QtWidgets import QButtonGroup, QDialog
from ..models import Incident, Priority, Status
from PySide6.QtCore import QDate
from .ui_incident_dialog import Ui_IncidentDialog


class IncidentDialog(QDialog, Ui_IncidentDialog):
    def __init__(self, parent=None, incident: Incident | None = None) -> None:
        super().__init__(parent)
        self.setupUi(self)
        self.dateEdit.setMinimumDate(QDate(2000, 1, 1))
        self.dateEdit.setSpecialValueText("Sin vencimiento")
        self.dateEdit.setDate(self.dateEdit.minimumDate())
        self._incident = incident

        self.category_combo = self.priority_combo_2
        self.category_combo.setEditable(True)

        self.status_combo.clear()
        for status in Status:
            self.status_combo.addItem(status.value, status)

        self.priority_group = QButtonGroup(self)
        self.priority_group.setExclusive(True)
        self._priority_by_button = {
            self.checkBox_7: Priority.HIGH,
            self.checkBox_9: Priority.MEDIUM,
            self.checkBox_8: Priority.LOW,
        }

        for button in self._priority_by_button:
            self.priority_group.addButton(button)

        self.checkBox_9.setChecked(True)
        self.pushButton.clicked.connect(self.accept)
        self.pushButton_2.clicked.connect(self.reject)

        if incident:
            self._load_incident(incident)
            
    def _load_incident(self, incident: Incident) -> None:
        self.title_edit.setText(incident.title)
        self.description_edit.setPlainText(incident.description)
        self.category_combo.setCurrentText(incident.category)
        self.assignee_edit.setText(incident.assignee)
        self.tags_edit.setText(", ".join(incident.tags))

        self.status_combo.setCurrentIndex(
            self.status_combo.findData(incident.status)
        )

        self.priority_group.setExclusive(False)
        for button in self._priority_by_button:
            button.setChecked(False)
        self.priority_group.setExclusive(True)

        for button, priority in self._priority_by_button.items():
            if priority == incident.priority:
                button.setChecked(True)

        if incident.due_date:
            date = QDate.fromString(incident.due_date, "yyyy-MM-dd")
            if date.isValid():
                self.dateEdit.setDate(date)
                
    def payload(self) -> dict[str, object]:
        button = self.priority_group.checkedButton()

        if button is not None:
            priority = self._priority_by_button[button]
        elif self._incident is not None:
            priority = self._incident.priority
        else:
            priority = Priority.MEDIUM

        due_date = ""
        if self.dateEdit.date() != self.dateEdit.minimumDate():
            due_date = self.dateEdit.date().toString("yyyy-MM-dd")

        return {
            "title": self.title_edit.text(),
            "description": self.description_edit.toPlainText(),
            "category": self.category_combo.currentText().strip() or "general",
            "priority": priority,
            "status": self.status_combo.currentData(),
            "assignee": self.assignee_edit.text(),
            "due_date": due_date,
            "tags": [
                tag.strip()
                for tag in self.tags_edit.text().split(",")
                if tag.strip()
            ],
        }

