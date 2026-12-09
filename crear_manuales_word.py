from pathlib import Path
import re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

base = Path(r"C:\Aplicacion\aulas-cbtis")
source = base / "INFORME_CHOQUES_AULAS.md"
text = source.read_text(encoding="utf-8")
lines = text.splitlines()

technical_start = next(i for i, line in enumerate(lines) if line.strip() == "## 18. Manual técnico de la aplicación")
user_start = next(i for i, line in enumerate(lines) if line.strip() == "## 19. Manual de usuario")

sections = {
    "MANUAL_TECNICO_CBTis234.docx": (technical_start, user_start),
    "MANUAL_USUARIO_CBTis234.docx": (user_start, len(lines)),
}

def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)

def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)

def add_markdown(doc, block):
    i = 0
    in_code = False
    code_lines = []
    code_language = ""

    while i < len(block):
        line = block[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            if not in_code:
                in_code = True
                code_language = stripped[3:].strip()
                code_lines = []
            else:
                table = doc.add_table(rows=1, cols=1)
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                cell = table.cell(0, 0)
                set_cell_shading(cell, "F2F2F2")
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after = Pt(3)
                run = p.add_run("\n".join(code_lines))
                run.font.name = "Consolas"
                run.font.size = Pt(9)
                run.font.color.rgb = RGBColor(31, 31, 31)
                in_code = False
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        if not stripped:
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < len(block) and re.match(r"^\|?[\s:|-]+\|", block[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(block) and block[i].strip().startswith("|"):
                rows.append([c.strip() for c in block[i].strip().strip("|").split("|")])
                i += 1
            table = doc.add_table(rows=1, cols=len(headers))
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            for j, header in enumerate(headers):
                cell = table.rows[0].cells[j]
                cell.text = header
                set_cell_shading(cell, "1F4E78")
                for run in cell.paragraphs[0].runs:
                    run.bold = True
                    run.font.color.rgb = RGBColor(255, 255, 255)
            set_repeat_table_header(table.rows[0])
            for row_data in rows:
                cells = table.add_row().cells
                for j, value in enumerate(row_data):
                    if j < len(cells):
                        cells[j].text = value
            i -= 0
            continue

        if stripped.startswith("### "):
            doc.add_heading(stripped[4:].strip(), level=3)
        elif stripped.startswith("## "):
            doc.add_heading(stripped[3:].strip(), level=2)
        elif stripped.startswith("# "):
            doc.add_heading(stripped[2:].strip(), level=1)
        elif stripped.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_inline_format(p, stripped[2:].strip())
        elif re.match(r"^\d+\. ", stripped):
            p = doc.add_paragraph(style="List Number")
            add_inline_format(p, re.sub(r"^\d+\. ", "", stripped))
        elif stripped.startswith("*") and stripped.endswith("*"):
            p = doc.add_paragraph()
            run = p.add_run(stripped.strip("*"))
            run.italic = True
        else:
            p = doc.add_paragraph()
            add_inline_format(p, stripped)
        i += 1

def add_inline_format(paragraph, text):
    parts = re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(9)
        else:
            paragraph.add_run(part)

def add_source_code_appendix(doc, base):
    doc.add_page_break()
    doc.add_heading("Apéndice A. Código fuente completo de la aplicación", level=1)
    doc.add_paragraph(
        "Esta sección incluye el código desarrollado para la aplicación. "
        "Se excluyen dependencias externas, archivos de datos, migraciones generadas y archivos compilados."
    )

    excluded_dirs = {"venv", "staticfiles", ".git", "__pycache__", "capturas"}
    included_extensions = {".py", ".html", ".txt", ".md"}
    source_files = []

    for path in sorted(base.rglob("*")):
        if not path.is_file() or any(part in excluded_dirs for part in path.parts):
            continue
        if path.suffix.lower() in included_extensions:
            if path.name in {"INFORME_CHOQUES_AULAS.md"}:
                continue
            if path.name == "crear_manuales_word.py":
                continue
            source_files.append(path)

    for path in source_files:
        relative = path.relative_to(base).as_posix()
        doc.add_heading(relative, level=2)
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            content = path.read_text(encoding="utf-8-sig", errors="replace")

        table = doc.add_table(rows=1, cols=1)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        set_cell_shading(cell, "F2F2F2")
        paragraph = cell.paragraphs[0]
        run = paragraph.add_run(content)
        run.font.name = "Consolas"
        run.font.size = Pt(7)
        run.font.color.rgb = RGBColor(31, 31, 31)

def add_user_screenshots(doc, base):
    doc.add_page_break()
    doc.add_heading("Apéndice B. Capturas de las funciones", level=1)

    screenshots = [
        ("capturas/01_pagina_principal.png", "Página principal, resumen, choques y tabla de horarios."),
        ("capturas/02_ocupacion_aulas.png", "Consulta de ocupación de aulas por día y turno."),
        ("capturas/03_busqueda_y_filtros.png", "Búsqueda de grupos, aulas y materias mediante filtros."),
        ("capturas/04_horario_grupo.png", "Consulta detallada del horario de un grupo."),
        ("capturas/05_panel_administrativo.png", "Acceso al panel administrativo autorizado."),
    ]

    for relative, caption in screenshots:
        image_path = base / relative
        if not image_path.exists():
            continue
        doc.add_heading(caption, level=2)
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = paragraph.add_run()
        run.add_picture(str(image_path), width=Inches(6.5))
        doc.add_paragraph(caption, style="Caption")

for filename, (start, end) in sections.items():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Pt(54)
    section.bottom_margin = Pt(54)
    section.left_margin = Pt(72)
    section.right_margin = Pt(72)

    styles = doc.styles
    styles["Normal"].font.name = "Aptos"
    styles["Normal"].font.size = Pt(10.5)
    styles["Title"].font.name = "Aptos Display"

    is_technical = filename.startswith("MANUAL_TECNICO")
    title = doc.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run("MANUAL TÉCNICO" if is_technical else "MANUAL DE USUARIO")

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("CBTis 234 · Aplicación web de horarios y aulas")
    run.bold = True

    period = doc.add_paragraph()
    period.alignment = WD_ALIGN_PARAGRAPH.CENTER
    period.add_run("Nuevo Laredo, Tamaulipas · Agosto 2026–enero 2027")

    doc.add_paragraph("_")
    add_markdown(doc, lines[start:end])

    if is_technical:
        add_source_code_appendix(doc, base)
    else:
        add_user_screenshots(doc, base)

    output = base / filename
    doc.save(output)
    print(output)
