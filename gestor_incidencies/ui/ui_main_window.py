# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QFormLayout,
    QGridLayout, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QStatusBar, QTableView, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(784, 598)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.mainLayout = QVBoxLayout(self.centralwidget)
        self.mainLayout.setSpacing(0)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(10, 10, 10, 10)
        self.headerLayout = QHBoxLayout()
        self.headerLayout.setObjectName(u"headerLayout")
        self.headerLayout.setContentsMargins(24, -1, 24, -1)
        self.appTitle = QLabel(self.centralwidget)
        self.appTitle.setObjectName(u"appTitle")

        self.headerLayout.addWidget(self.appTitle)

        self.refreshButton = QPushButton(self.centralwidget)
        self.refreshButton.setObjectName(u"refreshButton")

        self.headerLayout.addWidget(self.refreshButton)


        self.mainLayout.addLayout(self.headerLayout)

        self.sectionLayout = QHBoxLayout()
        self.sectionLayout.setObjectName(u"sectionLayout")
        self.sectionLayout.setContentsMargins(24, -1, 24, -1)
        self.sectionTitle = QLabel(self.centralwidget)
        self.sectionTitle.setObjectName(u"sectionTitle")

        self.sectionLayout.addWidget(self.sectionTitle)

        self.newIncidentButton = QPushButton(self.centralwidget)
        self.newIncidentButton.setObjectName(u"newIncidentButton")

        self.sectionLayout.addWidget(self.newIncidentButton)


        self.mainLayout.addLayout(self.sectionLayout)

        self.filterLayout = QGridLayout()
        self.filterLayout.setObjectName(u"filterLayout")
        self.filterLayout.setHorizontalSpacing(14)
        self.filterLayout.setVerticalSpacing(12)
        self.filterLayout.setContentsMargins(24, 16, 24, 16)
        self.searchLabel = QLabel(self.centralwidget)
        self.searchLabel.setObjectName(u"searchLabel")
        font = QFont()
        font.setBold(True)
        self.searchLabel.setFont(font)

        self.filterLayout.addWidget(self.searchLabel, 0, 0, 1, 1)

        self.searchEdit = QLineEdit(self.centralwidget)
        self.searchEdit.setObjectName(u"searchEdit")

        self.filterLayout.addWidget(self.searchEdit, 0, 1, 1, 1)

        self.statusLabel = QLabel(self.centralwidget)
        self.statusLabel.setObjectName(u"statusLabel")
        self.statusLabel.setFont(font)

        self.filterLayout.addWidget(self.statusLabel, 0, 2, 1, 1)

        self.statusCombo = QComboBox(self.centralwidget)
        self.statusCombo.addItem("")
        self.statusCombo.addItem("")
        self.statusCombo.addItem("")
        self.statusCombo.addItem("")
        self.statusCombo.setObjectName(u"statusCombo")

        self.filterLayout.addWidget(self.statusCombo, 0, 3, 1, 1)

        self.priorityLabel = QLabel(self.centralwidget)
        self.priorityLabel.setObjectName(u"priorityLabel")
        self.priorityLabel.setFont(font)

        self.filterLayout.addWidget(self.priorityLabel, 1, 0, 1, 1)

        self.priorityCombo = QComboBox(self.centralwidget)
        self.priorityCombo.addItem("")
        self.priorityCombo.addItem("")
        self.priorityCombo.addItem("")
        self.priorityCombo.addItem("")
        self.priorityCombo.setObjectName(u"priorityCombo")

        self.filterLayout.addWidget(self.priorityCombo, 1, 1, 1, 1)

        self.clearButton = QPushButton(self.centralwidget)
        self.clearButton.setObjectName(u"clearButton")

        self.filterLayout.addWidget(self.clearButton, 1, 2, 1, 2, Qt.AlignmentFlag.AlignRight)


        self.mainLayout.addLayout(self.filterLayout)

        self.contentLayout = QHBoxLayout()
        self.contentLayout.setSpacing(0)
        self.contentLayout.setObjectName(u"contentLayout")
        self.listPanel = QVBoxLayout()
        self.listPanel.setSpacing(0)
        self.listPanel.setObjectName(u"listPanel")
        self.listHeader = QLabel(self.centralwidget)
        self.listHeader.setObjectName(u"listHeader")

        self.listPanel.addWidget(self.listHeader)

        self.incidentTable = QTableView(self.centralwidget)
        self.incidentTable.setObjectName(u"incidentTable")
        self.incidentTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.incidentTable.setAlternatingRowColors(True)
        self.incidentTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.listPanel.addWidget(self.incidentTable)


        self.contentLayout.addLayout(self.listPanel)

        self.summaryPanel = QVBoxLayout()
        self.summaryPanel.setSpacing(12)
        self.summaryPanel.setObjectName(u"summaryPanel")
        self.summaryPanel.setContentsMargins(24, 0, 24, 20)
        self.summaryHeader = QLabel(self.centralwidget)
        self.summaryHeader.setObjectName(u"summaryHeader")

        self.summaryPanel.addWidget(self.summaryHeader)

        self.incidentId = QLabel(self.centralwidget)
        self.incidentId.setObjectName(u"incidentId")

        self.summaryPanel.addWidget(self.incidentId)

        self.incidentTitle = QLabel(self.centralwidget)
        self.incidentTitle.setObjectName(u"incidentTitle")

        self.summaryPanel.addWidget(self.incidentTitle)

        self.incidentDescription = QLabel(self.centralwidget)
        self.incidentDescription.setObjectName(u"incidentDescription")
        self.incidentDescription.setWordWrap(True)

        self.summaryPanel.addWidget(self.incidentDescription)

        self.detailsLayout = QFormLayout()
        self.detailsLayout.setObjectName(u"detailsLayout")
        self.detailStatusLabel = QLabel(self.centralwidget)
        self.detailStatusLabel.setObjectName(u"detailStatusLabel")
        self.detailStatusLabel.setFont(font)

        self.detailsLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.detailStatusLabel)

        self.detailStatus = QLabel(self.centralwidget)
        self.detailStatus.setObjectName(u"detailStatus")

        self.detailsLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.detailStatus)

        self.detailPriorityLabel = QLabel(self.centralwidget)
        self.detailPriorityLabel.setObjectName(u"detailPriorityLabel")
        self.detailPriorityLabel.setFont(font)

        self.detailsLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.detailPriorityLabel)

        self.detailPriority = QLabel(self.centralwidget)
        self.detailPriority.setObjectName(u"detailPriority")

        self.detailsLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.detailPriority)


        self.summaryPanel.addLayout(self.detailsLayout)

        self.viewDetailButton = QPushButton(self.centralwidget)
        self.viewDetailButton.setObjectName(u"viewDetailButton")

        self.summaryPanel.addWidget(self.viewDetailButton)

        self.actionsLayout = QHBoxLayout()
        self.actionsLayout.setObjectName(u"actionsLayout")
        self.editButton = QPushButton(self.centralwidget)
        self.editButton.setObjectName(u"editButton")

        self.actionsLayout.addWidget(self.editButton)

        self.moreButton = QPushButton(self.centralwidget)
        self.moreButton.setObjectName(u"moreButton")

        self.actionsLayout.addWidget(self.moreButton)


        self.summaryPanel.addLayout(self.actionsLayout)


        self.contentLayout.addLayout(self.summaryPanel)


        self.mainLayout.addLayout(self.contentLayout)

        self.footerLayout = QHBoxLayout()
        self.footerLayout.setObjectName(u"footerLayout")
        self.footerLayout.setContentsMargins(24, 12, -1, 12)
        self.visibleCount = QLabel(self.centralwidget)
        self.visibleCount.setObjectName(u"visibleCount")
        self.visibleCount.setFont(font)

        self.footerLayout.addWidget(self.visibleCount)


        self.mainLayout.addLayout(self.footerLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Gestor de incidencias", None))
        self.appTitle.setText(QCoreApplication.translate("MainWindow", u"GESTOR DE INCIDENCIAS", None))
        self.refreshButton.setText(QCoreApplication.translate("MainWindow", u"Actualizar", None))
        self.sectionTitle.setText(QCoreApplication.translate("MainWindow", u"Incidencias", None))
        self.newIncidentButton.setText(QCoreApplication.translate("MainWindow", u"+ Nueva incidencia", None))
        self.searchLabel.setText(QCoreApplication.translate("MainWindow", u"Buscar", None))
        self.searchEdit.setPlaceholderText("")
        self.statusLabel.setText(QCoreApplication.translate("MainWindow", u"Estado", None))
        self.statusCombo.setItemText(0, QCoreApplication.translate("MainWindow", u"Todos", None))
        self.statusCombo.setItemText(1, QCoreApplication.translate("MainWindow", u"Abierta", None))
        self.statusCombo.setItemText(2, QCoreApplication.translate("MainWindow", u"En curso", None))
        self.statusCombo.setItemText(3, QCoreApplication.translate("MainWindow", u"Cerrada", None))

        self.priorityLabel.setText(QCoreApplication.translate("MainWindow", u"Prioridad", None))
        self.priorityCombo.setItemText(0, QCoreApplication.translate("MainWindow", u"Todas", None))
        self.priorityCombo.setItemText(1, QCoreApplication.translate("MainWindow", u"Alta", None))
        self.priorityCombo.setItemText(2, QCoreApplication.translate("MainWindow", u"Media", None))
        self.priorityCombo.setItemText(3, QCoreApplication.translate("MainWindow", u"Baja", None))

        self.clearButton.setText(QCoreApplication.translate("MainWindow", u"Limpiar", None))
        self.listHeader.setText(QCoreApplication.translate("MainWindow", u"  L I S T A", None))
        self.summaryHeader.setText(QCoreApplication.translate("MainWindow", u"R E S U M E N   S E L E C C I O N A D O", None))
        self.incidentId.setText(QCoreApplication.translate("MainWindow", u"INC-0001", None))
        self.incidentTitle.setText(QCoreApplication.translate("MainWindow", u"Error al iniciar sesi\u00f3n", None))
        self.incidentDescription.setText(QCoreApplication.translate("MainWindow", u"Algunos usuarios no pueden acceder con sus credenciales habituales.", None))
        self.detailStatusLabel.setText(QCoreApplication.translate("MainWindow", u"Estado:", None))
        self.detailStatus.setText(QCoreApplication.translate("MainWindow", u"Abierta", None))
        self.detailPriorityLabel.setText(QCoreApplication.translate("MainWindow", u"Prioridad:", None))
        self.detailPriority.setText(QCoreApplication.translate("MainWindow", u"Alta", None))
        self.viewDetailButton.setText(QCoreApplication.translate("MainWindow", u"Ver detalle", None))
        self.editButton.setText(QCoreApplication.translate("MainWindow", u"Editar", None))
        self.moreButton.setText(QCoreApplication.translate("MainWindow", u"M\u00e1s  \u25be", None))
        self.visibleCount.setText(QCoreApplication.translate("MainWindow", u"3 incidencias visibles", None))
    # retranslateUi

