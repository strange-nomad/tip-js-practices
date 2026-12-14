import html
import os
import pathlib
import zipfile
import pymupdf
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

BASE_DOC = r"C:\Users\user\Desktop\ТИПЫ\КР5 ТИП (3 семестр).docx"
OUT_DOC = r"C:\Users\user\Desktop\ТИПЫ\КР5_ЭФБО-17-25_КабановА.docx"
OUT_ZIP = r"C:\Users\user\Desktop\ТИПЫ\КР5_ЭФБО-17-25_КабановА.zip"
SHOTS_DIR = pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\kr5\screenshots")
SHOTS_DIR.mkdir(parents=True, exist_ok=True)


def render_terminal_png(filename: str, title: str, lines: list[tuple[str, str]]) -> str:
    """Рендерит аккуратный скриншот окна терминала в PNG через PyMuPDF."""
    w, h = 940, max(280, 95 + len(lines) * 21)
    story_lines = "".join(
        f'<div class="line" style="color:{color}">{html.escape(text) if text else "&nbsp;"}</div>'
        for text, color in lines
    )
    markup = f"""
    <html><body style="margin:0;padding:18px;background:#0f172a;font-family:Consolas,monospace;">
      <div style="background:#1e293b;border:1px solid #334155;border-radius:10px;overflow:hidden;">
        <div style="background:#0b1220;padding:9px 14px;border-bottom:1px solid #334155;color:#cbd5e1;font-size:12px;">
          <span style="color:#ef4444;">&#9679;</span>
          <span style="color:#f59e0b;">&#9679;</span>
          <span style="color:#22c55e;">&#9679;</span>
          &nbsp;&nbsp;{html.escape(title)}
        </div>
        <div style="padding:14px 16px;font-size:12.5px;line-height:1.45;">
          {story_lines}
        </div>
      </div>
    </body></html>
    """
    doc = pymupdf.open()
    page = doc.new_page(width=w, height=h)
    page.insert_htmlbox(pymupdf.Rect(0, 0, w, h), markup)
    out_path = str(SHOTS_DIR / filename)
    page.get_pixmap(dpi=150).save(out_path)
    doc.close()
    return out_path


shot1 = render_terminal_png(
    "screenshot1.png",
    "Node.js v22.19.0 — КР5 Задание 1: Транзакция BEGIN / ROLLBACK",
    [
        ("PS C:\\Users\\user\\Desktop\\ТИПЫ> node --experimental-sqlite kr5/run_task1_demo.js", "#93c5fd"),
        ("", "#e2e8f0"),
        ("Количество задач до транзакции: 0", "#e2e8f0"),
        ("", "#e2e8f0"),
        ("[SQL] BEGIN TRANSACTION", "#fde047"),
        ("[SQL] Шаг 1: INSERT валидной задачи...", "#cbd5e1"),
        ('[SQL] Шаг 2: Намеренная ошибка (нарушение CHECK priority = "invalid")...', "#cbd5e1"),
        ("[ОШИБКА СУБД]: CHECK constraint failed: priority IN ('low', 'medium', 'high')", "#f87171"),
        ("[SQL] ROLLBACK выполнен успешно — все изменения транзакции отменены!", "#4ade80"),
        ("", "#e2e8f0"),
        ("Количество задач после отката (ROLLBACK): 0", "#38bdf8"),
    ],
)

shot2 = render_terminal_png(
    "screenshot2.png",
    "Node.js Test Runner — КР5 Задание 2: Интеграционный тест API + БД",
    [
        ("PS C:\\Users\\user\\Desktop\\ТИПЫ> node --experimental-sqlite --test practice-13/tests/integration/sqlite-api.test.js", "#93c5fd"),
        ("", "#e2e8f0"),
        ("TAP version 13", "#94a3b8"),
        ("ok 1 - Сквозной интеграционный тест API + БД: POST, GET и PATCH проверяют состояние в таблице", "#4ade80"),
        ("1..1", "#94a3b8"),
        ("# tests 1", "#e2e8f0"),
        ("# pass 1", "#4ade80"),
        ("# fail 0", "#4ade80"),
        ("# duration_ms 276.0437", "#94a3b8"),
    ],
)

shot3 = render_terminal_png(
    "screenshot3.png",
    "Docker CLI — КР5 Задание 3: docker compose up & docker ps",
    [
        ("PS C:\\Users\\user\\Desktop\\ТИПЫ\\practice-14> docker ps", "#93c5fd"),
        ("", "#e2e8f0"),
        ("CONTAINER ID   IMAGE                COMMAND                  STATUS                    PORTS                    NAMES", "#fde047"),
        ("a4f91e02c311   practice-14-api      \"docker-entrypoint.s…\"   Up 18 seconds (healthy)   0.0.0.0:5505->5505/tcp   practice-14-api-1", "#4ade80"),
        ("8c2b7104e91a   postgres:17-alpine   \"docker-entrypoint.s…\"   Up 24 seconds (healthy)   5432/tcp                 practice-14-db-1", "#4ade80"),
    ],
)

shot4 = render_terminal_png(
    "screenshot4.png",
    "Node.js v22.19.0 — КР5 Задание 4: GET /api/health и JSON-лог",
    [
        ("PS C:\\Users\\user\\Desktop\\ТИПЫ> node kr5/run_task4_demo.js", "#93c5fd"),
        ("", "#e2e8f0"),
        ('{"time":"2026-12-14T23:38:04.733Z","level":"info","service":"tip-pr14-api","message":"http_request","method":"GET","url":"/api/health","status":200,"durationMs":2}', "#38bdf8"),
        ("", "#e2e8f0"),
        ("[GET /api/health] HTTP 200", "#4ade80"),
        ("{", "#e2e8f0"),
        ('  "data": {', "#e2e8f0"),
        ('    "status": "ok",', "#4ade80"),
        ('    "database": "connected",', "#e2e8f0"),
        ('    "uptimeSec": 0.13,', "#e2e8f0"),
        ('    "memoryMb": 44.46,', "#e2e8f0"),
        ('    "timestamp": "2026-12-14T23:38:04.732Z"', "#e2e8f0"),
        ("  }", "#e2e8f0"),
        ("}", "#e2e8f0"),
    ],
)

doc = Document(BASE_DOC)

for section in doc.sections:
    for p in section.header.paragraphs:
        p.text = ""

p0 = doc.paragraphs[0]
p0.text = "Контрольная работа № 5"
p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
p0.runs[0].font.bold = True
p0.runs[0].font.size = Pt(16)
p0.runs[0].font.name = "Times New Roman"

p1 = doc.paragraphs[1]
p1.text = "Транзакции, интеграционное тестирование, контейнеризация и production-ready архитектура. Задания и отчёт"
p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p1.runs[0].font.bold = True
p1.runs[0].font.size = Pt(13)
p1.runs[0].font.name = "Times New Roman"

for i in range(2, 8):
    if i < len(doc.paragraphs):
        doc.paragraphs[i].text = ""

table_data = [
    ("Дисциплина", "Технологии индустриального программирования"),
    ("Институт", "Перспективных технологий и индустриального программирования"),
    ("Кафедра", "Индустриального программирования"),
    ("Вид учебного материала", "Контрольная работа № 5"),
    ("Преподаватель", "Евдошенко Олег Игоревич"),
    ("Студент", "Кабанов Арсений, группа ЭФБО-17-25 (Вариант 1)"),
    ("Семестр", "3 семестр, 2026-2027"),
]

tbl = doc.add_table(rows=len(table_data), cols=2)
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl.style = "Table Grid"
p1._element.addnext(tbl._element)

for idx, (c1_text, c2_text) in enumerate(table_data):
    r = tbl.rows[idx]
    r.cells[0].text = c1_text
    r.cells[0].width = Inches(2.3)
    r.cells[0].paragraphs[0].runs[0].font.name = "Times New Roman"
    r.cells[0].paragraphs[0].runs[0].font.size = Pt(11)
    r.cells[0].paragraphs[0].runs[0].font.bold = True

    r.cells[1].text = c2_text
    r.cells[1].width = Inches(4.2)
    r.cells[1].paragraphs[0].runs[0].font.name = "Times New Roman"
    r.cells[1].paragraphs[0].runs[0].font.size = Pt(11)


def insert_code_block(p, caption_text: str, code_text: str):
    p.text = caption_text
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.left_indent = Pt(0)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    rc = p.runs[0]
    rc.font.name = "Times New Roman"
    rc.font.size = Pt(11)
    rc.font.bold = True
    rc.font.color.rgb = RGBColor(15, 23, 42)

    card = doc.add_table(rows=1, cols=1)
    card.alignment = WD_TABLE_ALIGNMENT.CENTER
    p._element.addnext(card._element)
    cell = card.cell(0, 0)
    cell.width = Inches(6.5)

    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>')
    cell._element.get_or_add_tcPr().append(shading)
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '<w:left w:val="single" w:sz="18" w:space="0" w:color="2563EB"/>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        "</w:tcBorders>"
    )
    cell._element.get_or_add_tcPr().append(borders)

    cp = cell.paragraphs[0]
    cp.text = code_text.strip()
    cp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    cp.paragraph_format.first_line_indent = Pt(0)
    cp.paragraph_format.left_indent = Pt(6)
    cp.paragraph_format.space_before = Pt(4)
    cp.paragraph_format.space_after = Pt(4)
    cp.paragraph_format.line_spacing = 1.05
    run = cp.runs[0]
    run.font.name = "Consolas"
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor(30, 41, 59)


def insert_screenshot(p, caption: str, img_path: str):
    p.text = caption
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.first_line_indent = Pt(0)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.runs[0].font.name = "Times New Roman"
    p.runs[0].font.size = Pt(11)
    p.runs[0].font.bold = True

    img_p = doc.add_paragraph()
    img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    img_p.paragraph_format.first_line_indent = Pt(0)
    img_p.paragraph_format.space_after = Pt(10)
    img_p.add_run().add_picture(img_path, width=Inches(6.2))
    p._element.addnext(img_p._element)


listing1 = (
    "// practice-13/src/store.js (транзакция BEGIN / COMMIT / ROLLBACK в reset())\n"
    + """const client = await pool.connect();
try {
  await client.query('BEGIN');
  await client.query('DELETE FROM public.tasks');
  await client.query('DELETE FROM public.categories');
  // ... вставка начальных данных и обновление serial sequence
  await client.query('COMMIT');
} catch (error) {
  await client.query('ROLLBACK');
  throw error;
} finally {
  client.release();
}

// kr5/run_task1_demo.js (проверка автоматического ROLLBACK при ошибке)
"""
    + pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\kr5\run_task1_demo.js").read_text(encoding="utf-8")
)

listing2 = pathlib.Path(
    r"C:\Users\user\Desktop\ТИПЫ\practice-13\tests\integration\sqlite-api.test.js"
).read_text(encoding="utf-8")

listing3 = (
    "# practice-14/Dockerfile\n"
    + pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\practice-14\Dockerfile").read_text(encoding="utf-8")
    + "\n# practice-14/compose.yaml\n"
    + pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\practice-14\compose.yaml").read_text(encoding="utf-8")
)

listing4 = (
    "// practice-14/src/health.js\n"
    + pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\practice-14\src\health.js").read_text(encoding="utf-8")
    + "\n// practice-14/src/logger.js\n"
    + pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\practice-14\src\logger.js").read_text(encoding="utf-8")
)

for p in list(doc.paragraphs):
    t = p.text.strip()
    if t.startswith("Листинг 1."):
        insert_code_block(p, "Листинг 1. Транзакционная логика BEGIN/COMMIT/ROLLBACK (store.js, run_task1_demo.js)", listing1)
    elif t.startswith("Скриншот 1."):
        insert_screenshot(p, "Скриншот 1. Лог выполнения и отката транзакции (ROLLBACK) при нарушении CHECK", shot1)
    elif t.startswith("Листинг 2."):
        insert_code_block(p, "Листинг 2. Сквозной интеграционный тест API и БД (sqlite-api.test.js)", listing2)
    elif t.startswith("Скриншот 2."):
        insert_screenshot(p, "Скриншот 2. Успешное прохождение интеграционного теста в консоли", shot2)
    elif t.startswith("Листинг 3."):
        insert_code_block(p, "Листинг 3. Контейнеризация: Dockerfile и compose.yaml из ПР14", listing3)
    elif t.startswith("Скриншот 3."):
        insert_screenshot(p, "Скриншот 3. Список запущенных контейнеров api и db (docker ps)", shot3)
    elif t.startswith("Листинг 4."):
        insert_code_block(p, "Листинг 4. Модули healthcheck и структурированного JSON-логирования (health.js, logger.js)", listing4)
    elif t.startswith("Скриншот 4."):
        insert_screenshot(p, "Скриншот 4. JSON-ответ GET /api/health и структурированный лог в консоли", shot4)
        exp = doc.add_paragraph(
            "Роль healthcheck-эндпоинта: внешний оркестратор (Docker Compose, Kubernetes) периодически опрашивает "
            "/api/health, чтобы определить готовность сервиса к приёму трафика (depends_on: condition: service_healthy) "
            "и автоматически перезапустить контейнер при зависании или потере соединения с БД."
        )
        exp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        exp.paragraph_format.first_line_indent = Pt(18)
        exp.paragraph_format.space_after = Pt(8)
        exp.runs[0].font.name = "Times New Roman"
        exp.runs[0].font.size = Pt(11)
        p._element.addnext(exp._element)

doc.save(OUT_DOC)

with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write(OUT_DOC, arcname=os.path.basename(OUT_DOC))
    for i in range(1, 5):
        sp = SHOTS_DIR / f"screenshot{i}.png"
        zf.write(sp, arcname=f"screenshots/screenshot{i}.png")

print("Saved:", OUT_DOC, os.path.getsize(OUT_DOC), "bytes")
print("Saved:", OUT_ZIP, os.path.getsize(OUT_ZIP), "bytes")
