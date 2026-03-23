from __future__ import annotations

from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.models.reporte import ReportTable
from app.utils.session import Session


def export_report_to_pdf(report: ReportTable, output_path: str) -> None:
    doc = SimpleDocTemplate(output_path, pagesize=landscape(A4), leftMargin=24, rightMargin=24)
    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph("Sistema de Gestión Mundial 2026", styles["Title"]))
    content.append(Paragraph(report.titulo, styles["Heading2"]))

    user_name = Session.user.nombre_usuario if Session.user else "Sin sesión"
    role_name = Session.user.tipo_usuario if Session.user else "-"
    content.append(
        Paragraph(
            f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Usuario: {user_name} | Rol: {role_name}",
            styles["Normal"],
        )
    )
    content.append(Spacer(1, 10))

    if report.filtros:
        filtros_text = " | ".join(f"{k}: {v}" for k, v in report.filtros.items())
        content.append(Paragraph(f"Filtros: {filtros_text}", styles["Normal"]))
        content.append(Spacer(1, 8))

    data = [report.columnas]
    for row in report.filas:
        data.append([str(value) if value is not None else "" for value in row])

    table = Table(data, repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3b73")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#9aa5b1")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f6f8fb")]),
            ]
        )
    )
    content.append(table)
    doc.build(content)
