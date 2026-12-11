from math import isclose, sqrt

from PyQt6.QtWidgets import QFormLayout, QLabel, QSpinBox, QTabWidget

from common import button_row, checked, fields, page, read_numbers


def expressions(a):
    if a <= 0 or a == 16:
        raise ValueError("Для обеих формул требуется a > 0 и a ≠ 16.")
    fourth_root = sqrt(sqrt(a))
    plus = sqrt(a + 4 * fourth_root + 4)
    minus = sqrt(a - 4 * fourth_root + 4)
    # Домножаем разность корней на сопряжённое выражение для точности.
    z1 = 2 / (plus + minus)
    # Числитель и знаменатель z₂ равны a**0.5 − 4 на всей ОДЗ.
    return z1, 1.0


def payroll(base, plan, minimum):
    if base < 0 or plan < 0 or minimum <= 0:
        raise ValueError("Окладная часть и коэффициент ≥ 0, МРОТ > 0.")
    pay = base * (1 + 0.25 * plan) if plan >= 1 else base
    contribution = minimum * 0.30 + max(0, pay - minimum) * 0.15
    return pay, contribution, pay + contribution


def build():
    tabs = QTabWidget()
    widget, layout = page("Выражения")
    tabs.addTab(widget, "1. Выражения")
    formula = QLabel("z₁ = [√(a + 4·⁴√a + 4) − √(a − 4·⁴√a + 4)] / (4·⁴√a)\n"
                     "z₂ = (√a − 4) / [(⁴√a − 2)(⁴√a + 2)]")
    layout.addWidget(formula)
    form = QFormLayout()
    layout.addLayout(form)
    arg = fields(form, ("a",), (81,), numeric=True)
    results = fields(form, ("z₁", "z₂"), ("", ""), readonly=True)
    status = QLabel()
    status.setWordWrap(True)
    layout.addWidget(status)

    def evaluate():
        first, second = expressions(*read_numbers(arg))
        for field, value in zip(results, (first, second)):
            field.setText(f"{value:.6f}")
        equal = isclose(first, second, rel_tol=1e-9, abs_tol=1e-9)
        status.setText("Значения совпадают." if equal else
                       "Значения различаются. При a = 81 контрольный ответ для z₁ расходится с формулой.")

    button_row(layout, ("Рассчитать", lambda: checked(widget, evaluate)))
    evaluate()
    layout.addStretch()

    finance, finance_layout = page("Фонд оплаты труда")
    tabs.addTab(finance, "2. Фонд оплаты труда")
    form = QFormLayout()
    finance_layout.addLayout(form)
    ins = fields(form, ("Окладная часть, руб.", "Коэффициент плана", "МРОТ, руб."),
                 (100000, 1.2, 22440), numeric=True)
    digits = QSpinBox()
    digits.setRange(0, 8)
    digits.setValue(2)
    form.addRow("Знаков после запятой", digits)
    outs = fields(form, ("Начислено, руб.", "Взносы, руб.", "Полные затраты, руб."),
                  ("", "", ""), readonly=True)

    def evaluate_finance():
        for field, value in zip(outs, payroll(*read_numbers(ins))):
            field.setText(f"{value:.{digits.value()}f}")

    button_row(finance_layout, ("Рассчитать", lambda: checked(finance, evaluate_finance)))
    evaluate_finance()
    finance_layout.addStretch()
    return tabs
