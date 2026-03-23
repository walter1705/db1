from __future__ import annotations

from PySide6.QtWidgets import (
    QComboBox,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.services.catalogo_service import CatalogoService
from app.services.consulta_service import ConsultaService


class ConsultasWidget(QWidget):
    def __init__(self, consulta_service: ConsultaService, catalogo_service: CatalogoService) -> None:
        super().__init__()
        self.consulta_service = consulta_service
        self.catalogo_service = catalogo_service

        self.estadio_combo = QComboBox()
        self.table = QTableWidget(0, 0)

        self._build_ui()
        self._load_estadios()

    def _build_ui(self) -> None:
        title = QLabel("Consultas obligatorias")

        button_costoso_conf = QPushButton("Jugador más costoso por confederación")
        button_partidos_estadio = QPushButton("Partidos por estadio")
        button_equipo_pais = QPushButton("Equipo más costoso por país anfitrión")
        button_menores = QPushButton("Jugadores < 21 por equipo")

        button_costoso_conf.clicked.connect(self._run_q1)
        button_partidos_estadio.clicked.connect(self._run_q2)
        button_equipo_pais.clicked.connect(self._run_q3)
        button_menores.clicked.connect(self._run_q4)

        controls = QGridLayout()
        controls.addWidget(button_costoso_conf, 0, 0)
        controls.addWidget(button_equipo_pais, 0, 1)
        controls.addWidget(button_menores, 1, 0)

        estadio_row = QHBoxLayout()
        estadio_row.addWidget(button_partidos_estadio)
        estadio_row.addWidget(QLabel("Estadio"))
        estadio_row.addWidget(self.estadio_combo)
        controls.addLayout(estadio_row, 1, 1)

        self.table.horizontalHeader().setStretchLastSection(True)

        layout = QVBoxLayout()
        layout.addWidget(title)
        layout.addLayout(controls)
        layout.addWidget(self.table)
        self.setLayout(layout)

    def _load_estadios(self) -> None:
        self.estadio_combo.clear()
        for estadio_id, nombre in self.catalogo_service.estadios():
            self.estadio_combo.addItem(nombre, estadio_id)

    def _run_q1(self) -> None:
        self._execute_query(self.consulta_service.jugador_mas_costoso_por_confederacion)

    def _run_q2(self) -> None:
        estadio_id = self.estadio_combo.currentData()
        if estadio_id is None:
            QMessageBox.warning(self, "Consultas", "Debes seleccionar un estadio.")
            return
        self._execute_query(lambda: self.consulta_service.partidos_por_estadio(estadio_id))

    def _run_q3(self) -> None:
        self._execute_query(self.consulta_service.equipo_mas_costoso_por_pais)

    def _run_q4(self) -> None:
        self._execute_query(self.consulta_service.jugadores_menores_21)

    def _execute_query(self, query_callable) -> None:
        try:
            columns, rows = query_callable()
        except Exception as exc:
            QMessageBox.critical(self, "Consultas", f"No fue posible ejecutar la consulta.\n{exc}")
            return
        self._set_table(columns, rows)

    def _set_table(self, columns: list[str], rows: list[tuple]) -> None:
        self.table.clear()
        self.table.setColumnCount(len(columns))
        self.table.setHorizontalHeaderLabels(columns)
        self.table.setRowCount(len(rows))

        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem("" if value is None else str(value)))
        self.table.resizeColumnsToContents()
