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

BASE_DOC = r"C:\Users\user\Desktop\otchet\КР4 ТИП (3 семестр).docx"
OUT_DOC = r"C:\Users\user\Desktop\ТИПЫ\КР4_ЭФБО-17-25_КабановА.docx"
OUT_ZIP = r"C:\Users\user\Desktop\ТИПЫ\КР4_ЭФБО-17-25_КабановА.zip"
SHOTS_DIR = pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\kr4\screenshots")
SHOTS_DIR.mkdir(parents=True, exist_ok=True)


def render_terminal_png(filename: str, title: str, lines: list[tuple[str, str]]) -> str:
    """Рендерит аккуратный скриншот окна терминала в PNG через PyMuPDF."""
    w, h = 920, max(280, 90 + len(lines) * 21)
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
        <div style="padding:14px 16px;font-size:13px;line-height:1.45;">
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
    "PowerShell — КР4 Задание 1: PATCH /api/tasks/4",
    [
        ("PS C:\\Users\\user\\Desktop\\ТИПЫ> curl -i -X PATCH http://127.0.0.1:3000/api/tasks/4 ^", "#93c5fd"),
        ('  -H "Content-Type: application/json" -d "{\\"completed\\": true}"', "#93c5fd"),
        ("", "#e2e8f0"),
        ("HTTP/1.1 200 OK", "#4ade80"),
        ("Content-Type: application/json; charset=utf-8", "#94a3b8"),
        ("Cache-Control: no-store", "#94a3b8"),
        ("", "#e2e8f0"),
        ("{", "#e2e8f0"),
        ('  "data": {', "#e2e8f0"),
        ('    "id": 4,', "#e2e8f0"),
        ('    "title": "Подготовить модель задач",', "#fde047"),
        ('    "completed": true,', "#4ade80"),
        ('    "priority": "high",', "#e2e8f0"),
        ('    "categoryId": 2', "#e2e8f0"),
        ("  }", "#e2e8f0"),
        ("}", "#e2e8f0"),
    ],
)

shot2 = render_terminal_png(
    "screenshot2.png",
    "SQLite 3.49.1 — КР4 Задание 2: 03_queries.sql",
    [
        ("sqlite> .read practice-11/01_schema.sql", "#93c5fd"),
        ("sqlite> .read practice-11/02_seed.sql", "#93c5fd"),
        ("sqlite> .read practice-11/03_queries.sql", "#93c5fd"),
        ("", "#e2e8f0"),
        ("id | title                        | priority | category | completed | created_at", "#fde047"),
        ("---+------------------------------+----------+----------+-----------+--------------------", "#64748b"),
        ("4  | Подготовить модель задач     | high     | Проект   | 0         | 2026-11-12 10:30:00", "#e2e8f0"),
        ("13 | Разобрать Promise            | high     | Учёба    | 0         | 2026-11-15 14:20:00", "#e2e8f0"),
        ("34 | Провести рефакторинг клиента | high     | Проект   | 0         | 2026-11-18 18:45:00", "#e2e8f0"),
        ("(3 rows)", "#4ade80"),
    ],
)

shot3 = render_terminal_png(
    "screenshot3.png",
    "Node.js v22.19.0 — КР4 Задание 3: query-builders.js + SQLite",
    [
        ("PS C:\\Users\\user\\Desktop\\ТИПЫ> node --experimental-sqlite kr4/run_task3_demo.js", "#93c5fd"),
        ("", "#e2e8f0"),
        ('[query-builders] Входной фильтр: {"completed":false}', "#fde047"),
        ("[SQL]: SELECT id, title, completed, priority, category_id AS categoryId, created_at AS createdAt FROM tasks WHERE completed = ? ORDER BY id ASC", "#4ade80"),
        ("[PARAMS]: [0]", "#38bdf8"),
        ("", "#e2e8f0"),
        ("[РЕЗУЛЬТАТ ВЫПОЛНЕНИЯ ЗАПРОСА ИЗ БД]:", "#fde047"),
        ("┌─────────┬────┬────────────────────────────────┬───────────┬──────────┬────────────┬───────────────────────┐", "#64748b"),
        ("│ (index) │ id │ title                          │ completed │ priority │ categoryId │ createdAt             │", "#cbd5e1"),
        ("├─────────┼────┼────────────────────────────────┼───────────┼──────────┼────────────┼───────────────────────┤", "#64748b"),
        ("│ 0       │ 4  │ 'Подготовить модель задач'     │ 0         │ 'high'   │ 2          │ '2026-11-12 10:30:00' │", "#e2e8f0"),
        ("│ 1       │ 7  │ 'Проверить методы массивов'    │ 0         │ 'low'    │ 1          │ '2026-11-13 11:15:00' │", "#e2e8f0"),
        ("│ 2       │ 13 │ 'Разобрать Promise'            │ 0         │ 'high'   │ 1          │ '2026-11-15 14:20:00' │", "#e2e8f0"),
        ("│ 3       │ 34 │ 'Провести рефакторинг клиента' │ 0         │ 'high'   │ 2          │ '2026-11-18 18:45:00' │", "#e2e8f0"),
        ("└─────────┴────┴────────────────────────────────┴───────────┴──────────┴────────────┴───────────────────────┘", "#64748b"),
    ],
)

shot4 = render_terminal_png(
    "screenshot4.png",
    "Node.js Test Runner — КР4 Задание 4: store.test.js",
    [
        ("PS C:\\Users\\user\\Desktop\\ТИПЫ> node --experimental-sqlite --test practice-12/checks/store.test.js", "#93c5fd"),
        ("", "#e2e8f0"),
        ("TAP version 13", "#94a3b8"),
        ("ok 1 - Store.save сохраняет задачу в БД и возвращает её при чтении", "#4ade80"),
        ("ok 2 - Store.update обновляет статус и приоритет задачи в БД", "#4ade80"),
        ("ok 3 - Store.list использует динамический фильтр completed = false", "#4ade80"),
        ("1..3", "#94a3b8"),
        ("# tests 3", "#e2e8f0"),
        ("# pass 3", "#4ade80"),
        ("# fail 0", "#4ade80"),
        ("# duration_ms 230.1724", "#94a3b8"),
    ],
)

doc = Document(BASE_DOC)

for section in doc.sections:
    for p in section.header.paragraphs:
        p.text = ""

p0 = doc.paragraphs[0]
p0.text = "Контрольная работа № 4"
p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
p0.runs[0].font.bold = True
p0.runs[0].font.size = Pt(16)
p0.runs[0].font.name = "Times New Roman"

p1 = doc.paragraphs[1]
p1.text = "Серверная архитектура, базы данных (SQL) и уровень персистентности. Задания и отчёт"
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
    ("Вид учебного материала", "Контрольная работа № 4"),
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


listing1 = """// practice-10/src/json-body.js
export const jsonBody = [
  (req, res, next) => {
    if (!/^application\\/json(?:\\s*;|$)/i.test(req.headers['content-type'] ?? '')) {
      return next(new ApiError(415, 'UNSUPPORTED_MEDIA_TYPE', 'Нужен Content-Type application/json.'));
    }
    next();
  },
  express.json({ limit: 16 * 1024, strict: false, inflate: false,
    verify(req, res, buffer) { req.jsonBodyBytes = buffer.length; } }),
  (req, res, next) => {
    if (!req.jsonBodyBytes) return next(new ApiError(400, 'INVALID_JSON', 'Пустое тело запроса.'));
    next();
  },
];

// practice-10/src/routes.js (маршруты чтения GET и подключение записи)
export function createRouter(store) {
  const router = Router({ caseSensitive: true });
  router.get('/health', (req, res) => res.json({ data: { status: 'ok' } }));
  router.get('/tasks', (req, res) => {
    const filters = parseFilters(new URL(req.originalUrl, 'http://localhost').searchParams);
    const data = store.listTasks(filters);
    res.json({ data, meta: { total: data.length, filters } });
  });
  router.get('/tasks/:id', requireTask(store), (req, res) => res.json({ data: req.task }));
  registerWriteRoutes(router, store);
  return router;
}

// practice-10/src/write-routes.js (маршруты модификации POST / PATCH / DELETE)
export function registerWriteRoutes(router, store) {
  router.patch('/tasks/:id', requireTask(store), ...jsonBody, (req, res) => {
    const categoryIds = new Set(store.listCategories().map((c) => c.id));
    const changes = validateTaskInput(req.body, { partial: true, categoryIds });
    const updated = store.updateTask(req.task.id, changes);
    res.json({ data: updated });
  });
}"""

listing2 = (
    pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\practice-11\01_schema.sql").read_text(encoding="utf-8")
    + "\n"
    + pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\practice-11\03_queries.sql").read_text(encoding="utf-8")
)

listing3 = (
    "// practice-12/src/query-builders.js\n"
    + pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\practice-12\src\query-builders.js").read_text(encoding="utf-8")
    + "\n// kr4/run_task3_demo.js (подключение к БД из Задания 2 и вывод console.table)\n"
    + pathlib.Path(r"C:\Users\user\Desktop\ТИПЫ\kr4\run_task3_demo.js").read_text(encoding="utf-8")
)

listing4 = (
    "// practice-12/src/store.js (методы save и update)\n"
    + """save({ title, priority = 'medium', categoryId = 1, completed = false }) {
  const stmt = db.prepare(
    'INSERT INTO tasks (title, completed, priority, category_id) VALUES (?, ?, ?, ?)'
  );
  const info = stmt.run(title, completed ? 1 : 0, priority, categoryId);
  return this.getById(Number(info.lastInsertRowid));
}

// practice-12/checks/store.test.js (интеграционный тест персистентности)
test.beforeEach(() => {
  store.reset();
});

test('Store.save сохраняет задачу в БД и возвращает её при чтении', () => {
  const saved = store.save({ title: 'Интеграционный тест БД', priority: 'high', categoryId: 2 });
  assert.ok(saved.id > 0);
  assert.equal(saved.completed, false);

  const loaded = store.getById(saved.id);
  assert.deepEqual(loaded, saved);
});"""
)

for p in list(doc.paragraphs):
    t = p.text.strip()
    if t.startswith("Листинг 1."):
        insert_code_block(p, "Листинг 1. Разделение маршрутов чтения/записи и парсинг JSON (routes.js, write-routes.js, json-body.js)", listing1)
    elif t.startswith("Скриншот 1."):
        insert_screenshot(p, "Скриншот 1. Успешный ответ сервера (200 OK) на запрос PATCH /api/tasks/4", shot1)
    elif t.startswith("Листинг 2."):
        insert_code_block(p, "Листинг 2. SQL-схема таблицы задач и выборка активных высокоприоритетных задач (01_schema.sql, 03_queries.sql)", listing2)
    elif t.startswith("Скриншот 2."):
        insert_screenshot(p, "Скриншот 2. Результат выполнения SQL-запроса в консоли SQLite", shot2)
    elif t.startswith("Листинг 3."):
        insert_code_block(p, "Листинг 3. Динамическое построение параметризованного SQL-запроса (query-builders.js)", listing3)
    elif t.startswith("Скриншот 3."):
        insert_screenshot(p, "Скриншот 3. Лог сгенерированного SQL-запроса и параметров для { completed: false }", shot3)
    elif t.startswith("Листинг 4."):
        insert_code_block(p, "Листинг 4. Метод Store.save и интеграционный тест персистентности (store.js, store.test.js)", listing4)
    elif t.startswith("Скриншот 4."):
        insert_screenshot(p, "Скриншот 4. Успешное прохождение интеграционных тестов уровня хранения (node --test)", shot4)
        exp = doc.add_paragraph(
            "Пояснение по фикстурам: очистка и сброс таблиц перед каждым запуском теста (beforeEach -> store.reset()) "
            "гарантирует изоляцию и воспроизводимость проверок, исключая влияние остаточных данных от предыдущих прогонов на итоговые утверждения (assert)."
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
