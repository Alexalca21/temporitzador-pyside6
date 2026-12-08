# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'incident_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDateEdit,
    QDialog, QFormLayout, QGridLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTextEdit,
    QVBoxLayout, QWidget)

class Ui_IncidentDialog(object):
    def setupUi(self, IncidentDialog):
        if not IncidentDialog.objectName():
            IncidentDialog.setObjectName(u"IncidentDialog")
        IncidentDialog.resize(676, 608)
        self.verticalLayoutWidget = QWidget(IncidentDialog)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(20, 20, 631, 101))
        self.verticalLayout_4 = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")

        self.verticalLayout_4.addWidget(self.label)

        self.title_label = QLabel(self.verticalLayoutWidget)
        self.title_label.setObjectName(u"title_label")

        self.verticalLayout_4.addWidget(self.title_label)

        self.title_edit = QLineEdit(self.verticalLayoutWidget)
        self.title_edit.setObjectName(u"title_edit")

        self.verticalLayout_4.addWidget(self.title_edit)

        self.verticalLayoutWidget_2 = QWidget(IncidentDialog)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(20, 140, 631, 141))
        self.verticalLayout_5 = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.description_label = QLabel(self.verticalLayoutWidget_2)
        self.description_label.setObjectName(u"description_label")

        self.verticalLayout_5.addWidget(self.description_label)

        self.description_edit = QTextEdit(self.verticalLayoutWidget_2)
        self.description_edit.setObjectName(u"description_edit")

        self.verticalLayout_5.addWidget(self.description_edit)

        self.verticalLayoutWidget_3 = QWidget(IncidentDialog)
        self.verticalLayoutWidget_3.setObjectName(u"verticalLayoutWidget_3")
        self.verticalLayoutWidget_3.setGeometry(QRect(20, 320, 341, 221))
        self.verticalLayout_8 = QVBoxLayout(self.verticalLayoutWidget_3)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.category_label = QLabel(self.verticalLayoutWidget_3)
        self.category_label.setObjectName(u"category_label")

        self.verticalLayout_8.addWidget(self.category_label)

        self.priority_combo_2 = QComboBox(self.verticalLayoutWidget_3)
        self.priority_combo_2.setObjectName(u"priority_combo_2")

        self.verticalLayout_8.addWidget(self.priority_combo_2)

        self.status_label = QLabel(self.verticalLayoutWidget_3)
        self.status_label.setObjectName(u"status_label")

        self.verticalLayout_8.addWidget(self.status_label)

        self.status_combo = QComboBox(self.verticalLayoutWidget_3)
        self.status_combo.setObjectName(u"status_combo")

        self.verticalLayout_8.addWidget(self.status_combo)

        self.due_date_label = QLabel(self.verticalLayoutWidget_3)
        self.due_date_label.setObjectName(u"due_date_label")

        self.verticalLayout_8.addWidget(self.due_date_label)

        self.dateEdit = QDateEdit(self.verticalLayoutWidget_3)
        self.dateEdit.setObjectName(u"dateEdit")

        self.verticalLayout_8.addWidget(self.dateEdit)

        self.formLayoutWidget = QWidget(IncidentDialog)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(430, 560, 221, 31))
        self.formLayout_2 = QFormLayout(self.formLayoutWidget)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setContentsMargins(0, 0, 0, 0)
        self.pushButton_2 = QPushButton(self.formLayoutWidget)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.pushButton_2)

        self.pushButton = QPushButton(self.formLayoutWidget)
        self.pushButton.setObjectName(u"pushButton")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.pushButton)

        self.verticalLayoutWidget_4 = QWidget(IncidentDialog)
        self.verticalLayoutWidget_4.setObjectName(u"verticalLayoutWidget_4")
        self.verticalLayoutWidget_4.setGeometry(QRect(370, 390, 291, 151))
        self.verticalLayout_13 = QVBoxLayout(self.verticalLayoutWidget_4)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.assignee_label = QLabel(self.verticalLayoutWidget_4)
        self.assignee_label.setObjectName(u"assignee_label")

        self.verticalLayout_13.addWidget(self.assignee_label)

        self.assignee_edit = QLineEdit(self.verticalLayoutWidget_4)
        self.assignee_edit.setObjectName(u"assignee_edit")

        self.verticalLayout_13.addWidget(self.assignee_edit)

        self.tags_label = QLabel(self.verticalLayoutWidget_4)
        self.tags_label.setObjectName(u"tags_label")

        self.verticalLayout_13.addWidget(self.tags_label)

        self.tags_edit = QLineEdit(self.verticalLayoutWidget_4)
        self.tags_edit.setObjectName(u"tags_edit")

        self.verticalLayout_13.addWidget(self.tags_edit)

        self.verticalLayoutWidget_5 = QWidget(IncidentDialog)
        self.verticalLayoutWidget_5.setObjectName(u"verticalLayoutWidget_5")
        self.verticalLayoutWidget_5.setGeometry(QRect(370, 320, 181, 41))
        self.verticalLayout_14 = QVBoxLayout(self.verticalLayoutWidget_5)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.priority_label = QLabel(self.verticalLayoutWidget_5)
        self.priority_label.setObjectName(u"priority_label")

        self.verticalLayout_14.addWidget(self.priority_label)

        self.gridLayoutWidget = QWidget(IncidentDialog)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(370, 360, 281, 31))
        self.gridLayout_4 = QGridLayout(self.gridLayoutWidget)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.gridLayout_4.setContentsMargins(0, 0, 0, 0)
        self.checkBox_7 = QCheckBox(self.gridLayoutWidget)
        self.checkBox_7.setObjectName(u"checkBox_7")

        self.gridLayout_4.addWidget(self.checkBox_7, 0, 0, 1, 1)

        self.checkBox_9 = QCheckBox(self.gridLayoutWidget)
        self.checkBox_9.setObjectName(u"checkBox_9")

        self.gridLayout_4.addWidget(self.checkBox_9, 0, 1, 1, 1)

        self.checkBox_8 = QCheckBox(self.gridLayoutWidget)
        self.checkBox_8.setObjectName(u"checkBox_8")

        self.gridLayout_4.addWidget(self.checkBox_8, 0, 2, 1, 1)


        self.retranslateUi(IncidentDialog)

        QMetaObject.connectSlotsByName(IncidentDialog)
    # setupUi

    def retranslateUi(self, IncidentDialog):
        IncidentDialog.setWindowTitle(QCoreApplication.translate("IncidentDialog", u"Incidencia", None))
        self.label.setText(QCoreApplication.translate("IncidentDialog", u"                                                                                NUEVA INCIDENCIA", None))
        self.title_label.setText(QCoreApplication.translate("IncidentDialog", u"Titol*", None))
        self.description_label.setText(QCoreApplication.translate("IncidentDialog", u"Descripci\u00f3n*", None))
        self.category_label.setText(QCoreApplication.translate("IncidentDialog", u"Categoria", None))
        self.status_label.setText(QCoreApplication.translate("IncidentDialog", u"Estado", None))
        self.due_date_label.setText(QCoreApplication.translate("IncidentDialog", u"Vencimiento", None))
        self.pushButton_2.setText(QCoreApplication.translate("IncidentDialog", u"Cancelar", None))
        self.pushButton.setText(QCoreApplication.translate("IncidentDialog", u"Guardar Incidencia", None))
        self.assignee_label.setText(QCoreApplication.translate("IncidentDialog", u"Responsable", None))
        self.tags_label.setText(QCoreApplication.translate("IncidentDialog", u"Etiquetas", None))
        self.priority_label.setText(QCoreApplication.translate("IncidentDialog", u"Prioridad", None))
        self.checkBox_7.setText(QCoreApplication.translate("IncidentDialog", u"Alta", None))
        self.checkBox_9.setText(QCoreApplication.translate("IncidentDialog", u"Media", None))
        self.checkBox_8.setText(QCoreApplication.translate("IncidentDialog", u"Baja", None))
    # retranslateUi

