from math import isfinite

from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QColor, QRegularExpressionValidator
from PyQt6.QtWidgets import (
    QAbstractItemView, QDialog, QDialogButtonBox, QFormLayout, QHBoxLayout,
    QLineEdit, QMessageBox, QPushButton, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget,
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


STYLE = """
QWidget { font-size: 14px; color: #17283e; }
QLineEdit, QComboBox, QSpinBox, QDateEdit, QTableWidget, QTextEdit { padding: 5px; background: white; }
QPushButton { padding: 6px 12px; }
QGroupBox { margin-top: 13px; padding-top: 10px; font-weight: bold; }
QGroupBox::title { subcontrol-origin: margin; left: 8px; }
QHeaderView::section { padding: 6px; background: #e6eef7; border: 0; font-weight: bold; }
"""


def number(value):
    try:
        result = float(str(value).strip().replace(",", "."))
    except ValueError as exc:
        raise ValueError("Введите число, используя запятую или точку.") from exc
    if not isfinite(result):
        raise ValueError("Введите конечное число.")
    return result


def fields(layout, labels, values, *, numeric=False, readonly=False):
    result = []
    for label, value in zip(labels, values, strict=True):
        field = QLineEdit(str(value))
        if numeric:
            expression = QRegularExpression(r"[+-]?[0-9]*[.,]?[0-9]*")
            field.setValidator(QRegularExpressionValidator(expression, field))
        field.setReadOnly(readonly)
        layout.addRow(label, field)
        result.append(field)
    return result


def read_numbers(inputs):
    return [number(field.text()) for field in inputs]


def button_row(layout, *actions):
    row = QHBoxLayout()
    for title, action in actions:
        button = QPushButton(title)
        button.clicked.connect(action)
        row.addWidget(button)
    row.addStretch()
    layout.addLayout(row)


def checked(parent, action):
    try:
        action()
    except (ValueError, KeyError, TypeError, ArithmeticError, OSError) as exc:
        QMessageBox.warning(parent, "Проверь данные", str(exc))


def table():
    widget = QTableWidget()
    widget.setAlternatingRowColors(True)
    widget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    widget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    return widget


def show_rows(widget, headers, rows, colors=None):
    rows = list(rows)
    widget.clear()
    widget.setColumnCount(len(headers))
    widget.setHorizontalHeaderLabels(headers)
    widget.setRowCount(len(rows))
    for row_index, row in enumerate(rows):
        for column, value in enumerate(row):
            item = QTableWidgetItem(str(value))
            if colors and colors[row_index]:
                item.setBackground(QColor(colors[row_index]))
            widget.setItem(row_index, column, item)
    widget.resizeColumnsToContents()
    widget.horizontalHeader().setStretchLastSection(True)


def chart(layout):
    canvas = FigureCanvasQTAgg(Figure(figsize=(6, 3), layout="constrained"))
    layout.addWidget(canvas)
    return canvas


def edit_record(parent, title, labels, values, parse):
    dialog = QDialog(parent)
    dialog.setWindowTitle(title)
    layout = QVBoxLayout(dialog)
    form = QFormLayout()
    layout.addLayout(form)
    inputs = fields(form, labels, values)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
    layout.addWidget(buttons)
    result = None

    def commit():
        nonlocal result
        result = parse([field.text() for field in inputs])
        dialog.accept()

    buttons.accepted.connect(lambda: checked(dialog, commit))
    buttons.rejected.connect(dialog.reject)
    dialog.exec()
    return result


def page(title):
    widget = QWidget()
    widget.setWindowTitle(title)
    return widget, QVBoxLayout(widget)
