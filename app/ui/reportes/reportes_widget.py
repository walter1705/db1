from __future__ import annotations

from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.models.reporte import ReportTable
from app.services.catalogo_service import CatalogoService
from app.services.reporte_service import ReporteService
from app.utils.pdf_generator import export_report_to_pdf


class ReportesWidget(QWidget):
    def __init__(self, reporte_service: ReporteService, catalogo_service: CatalogoService) -> None:
        super().__init__()
        self.reporte_service = reporte_service
        self.catalogo_service = catalogo_service
        self._last_report: ReportTable | None = None

        self.report_combo = QComboBox()
        self.run_button = QPushButton("Ejecutar reporte")
        self.export_button = QPushButton("Exportar PDF")
        self.table = QTableWidget(0, 0)
        self.filter_stack = QStackedWidget()

        self.r1_desde = QDateEdit()
        self.r1_desde.setCalendarPopup(True)
        self.r1_desde.setDate(QDate.currentDate().addMonths(-1))
        self.r1_hasta = QDateEdit()
        self.r1_hasta.setCalendarPopup(True)
        self.r1_hasta.setDate(QDate.currentDate())

        self.r2_peso_min = QDoubleSpinBox()
        self.r2_peso_min.setRange(0, 200)
        self.r2_peso_min.setDecimals(2)
        self.r2_peso_min.setSpecialValueText("")
        self.r2_peso_max = QDoubleSpinBox()
        self.r2_peso_max.setRange(0, 200)
        self.r2_peso_max.setDecimals(2)
        self.r2_peso_max.setSpecialValueText("")
        self.r2_estatura_min = QDoubleSpinBox()
        self.r2_estatura_min.setRange(0, 3)
        self.r2_estatura_min.setDecimals(2)
        self.r2_estatura_min.setSpecialValueText("")
        self.r2_estatura_max = QDoubleSpinBox()
        self.r2_estatura_max.setRange(0, 3)
        self.r2_estatura_max.setDecimals(2)
        self.r2_estatura_max.setSpecialValueText("")
        self.r2_equipo_combo = QComboBox()

        self._build_ui()
        self._load_catalogs()

    def _build_ui(self) -> None:
        self.report_combo.addItem("R1 Bitácora por rango", "r1")
        self.report_combo.addItem("R2 Jugadores filtrados", "r2")
        self.report_combo.addItem("R3 Valor por equipo y confederación", "r3")
        self.report_combo.addItem("R4 Equipos por país anfitrión", "r4")
        self.report_combo.currentIndexChanged.connect(self._on_report_changed)

        top = QHBoxLayout()
        top.addWidget(QLabel("Reporte"))
        top.addWidget(self.report_combo)
        top.addWidget(self.run_button)
        top.addWidget(self.export_button)
        top.addStretch()

        self.run_button.clicked.connect(self._run_report)
        self.export_button.clicked.connect(self._export_pdf)

        # Filtros R1
        r1_widget = QWidget()
        r1_layout = QFormLayout()
        r1_layout.addRow("Desde", self.r1_desde)
        r1_layout.addRow("Hasta", self.r1_hasta)
        r1_widget.setLayout(r1_layout)

        # Filtros R2
        r2_widget = QWidget()
        r2_layout = QFormLayout()
        r2_layout.addRow("Peso mínimo", self.r2_peso_min)
        r2_layout.addRow("Peso máximo", self.r2_peso_max)
        r2_layout.addRow("Estatura mínima", self.r2_estatura_min)
        r2_layout.addRow("Estatura máxima", self.r2_estatura_max)
        r2_layout.addRow("Equipo", self.r2_equipo_combo)
        r2_widget.setLayout(r2_layout)

        # Sin filtros R3/R4
        r3_widget = QWidget()
        r3_widget.setLayout(QFormLayout())
        r4_widget = QWidget()
        r4_widget.setLayout(QFormLayout())

        self.filter_stack.addWidget(r1_widget)
        self.filter_stack.addWidget(r2_widget)
        self.filter_stack.addWidget(r3_widget)
        self.filter_stack.addWidget(r4_widget)

        layout = QVBoxLayout()
        layout.addLayout(top)
        layout.addWidget(self.filter_stack)
        layout.addWidget(self.table)
        self.setLayout(layout)

    def _load_catalogs(self) -> None:
        self.r2_equipo_combo.clear()
        self.r2_equipo_combo.addItem("Todos", None)
        for equipo_id, nombre in self.catalogo_service.equipos():
            self.r2_equipo_combo.addItem(nombre, equipo_id)

    def _on_report_changed(self) -> None:
        report_key = self.report_combo.currentData()
        index_map = {"r1": 0, "r2": 1, "r3": 2, "r4": 3}
        self.filter_stack.setCurrentIndex(index_map.get(report_key, 0))

    def _run_report(self) -> None:
        report_key = self.report_combo.currentData()
        try:
            if report_key == "r1":
                report = self.reporte_service.reporte_bitacora(
                    self.r1_desde.date().toPython(),
                    self.r1_hasta.date().toPython(),
                )
            elif report_key == "r2":
                peso_min = self._none_if_zero(self.r2_peso_min.value())
                peso_max = self._none_if_zero(self.r2_peso_max.value())
                estatura_min = self._none_if_zero(self.r2_estatura_min.value())
                estatura_max = self._none_if_zero(self.r2_estatura_max.value())
                id_equipo = self.r2_equipo_combo.currentData()
                report = self.reporte_service.reporte_jugadores_filtrados(
                    peso_min=peso_min,
                    peso_max=peso_max,
                    estatura_min=estatura_min,
                    estatura_max=estatura_max,
                    id_equipo=id_equipo,
                    equipo_texto=self.r2_equipo_combo.currentText() if id_equipo else "Todos",
                )
            elif report_key == "r3":
                report = self.reporte_service.reporte_valor_equipos()
            else:
                report = self.reporte_service.reporte_equipos_por_pais()
        except Exception as exc:
            QMessageBox.critical(self, "Reportes", f"No fue posible ejecutar el reporte.\n{exc}")
            return

        self._last_report = report
        self._set_table(report.columnas, report.filas)

    def _export_pdf(self) -> None:
        if self._last_report is None:
            QMessageBox.information(self, "Reportes", "Primero debes ejecutar un reporte.")
            return

        default_name = self._last_report.titulo.lower().replace(" ", "_") + ".pdf"
        output_path, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar reporte PDF",
            default_name,
            "PDF files (*.pdf)",
        )
        if not output_path:
            return
        if not output_path.lower().endswith(".pdf"):
            output_path = f"{output_path}.pdf"

        try:
            export_report_to_pdf(self._last_report, output_path)
        except Exception as exc:
            QMessageBox.critical(self, "Reportes", f"No fue posible exportar el PDF.\n{exc}")
            return

        QMessageBox.information(self, "Reportes", f"PDF exportado en:\n{output_path}")

    def _set_table(self, columns: list[str], rows: list[tuple]) -> None:
        self.table.clear()
        self.table.setColumnCount(len(columns))
        self.table.setHorizontalHeaderLabels(columns)
        self.table.setRowCount(len(rows))
        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem("" if value is None else str(value)))
        self.table.resizeColumnsToContents()

    @staticmethod
    def _none_if_zero(value: float) -> float | None:
        return None if value <= 0 else value
