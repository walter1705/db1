from __future__ import annotations


def build_app_stylesheet() -> str:
    return """
QWidget {
    background-color: #FFF6F6;
    color: #2C687B;
    font-size: 13px;
}

QMainWindow {
    background-color: #FFF6F6;
}

QLabel#titleLabel {
    font-size: 22px;
    font-weight: 700;
    color: #2C687B;
}

QLabel#subtitleLabel {
    color: #2C687B;
    font-size: 13px;
}

QGroupBox {
    border: 1px solid #8CC7C4;
    border-radius: 8px;
    margin-top: 10px;
    padding: 10px;
    font-weight: 600;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 4px;
    color: #2C687B;
}

QLineEdit,
QDateEdit,
QDateTimeEdit,
QComboBox,
QSpinBox,
QDoubleSpinBox,
QListWidget,
QTableWidget {
    background-color: #FFFFFF;
    border: 1px solid #8CC7C4;
    border-radius: 6px;
    padding: 4px 6px;
    color: #2C687B;
}

QLineEdit:focus,
QDateEdit:focus,
QDateTimeEdit:focus,
QComboBox:focus,
QSpinBox:focus,
QDoubleSpinBox:focus {
    border: 2px solid #DB1A1A;
}

QPushButton {
    background-color: #2C687B;
    border: 1px solid #2C687B;
    border-radius: 8px;
    color: #FFF6F6;
    padding: 7px 12px;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #245768;
}

QPushButton:pressed {
    background-color: #1F4B59;
}

QPushButton:disabled {
    background-color: #8CC7C4;
    border-color: #8CC7C4;
    color: #FFF6F6;
}

QHeaderView::section {
    background-color: #8CC7C4;
    color: #2C687B;
    font-weight: 700;
    border: none;
    border-right: 1px solid #FFF6F6;
    padding: 6px;
}

QTableWidget {
    gridline-color: #8CC7C4;
    alternate-background-color: #FFF6F6;
}

QTableWidget::item:selected {
    background-color: #DB1A1A;
    color: #FFF6F6;
}

QListWidget::item {
    padding: 8px;
    border-radius: 6px;
}

QListWidget::item:selected {
    background-color: #DB1A1A;
    color: #FFF6F6;
}
"""
