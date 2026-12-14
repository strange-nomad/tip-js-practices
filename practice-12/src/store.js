// Слой хранения задач поверх SQLite (node:sqlite)
import { buildTasksQuery } from './query-builders.js';

export function createDbStore(db) {
  const mapRow = (row) => (row ? { ...row, completed: Boolean(row.completed) } : null);

  return {
    init() {
      db.exec(`
        CREATE TABLE IF NOT EXISTS categories (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          name TEXT NOT NULL UNIQUE
        );
        CREATE TABLE IF NOT EXISTS tasks (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          title TEXT NOT NULL,
          completed INTEGER NOT NULL DEFAULT 0,
          priority TEXT NOT NULL DEFAULT 'medium',
          category_id INTEGER NOT NULL REFERENCES categories(id),
          created_at TEXT NOT NULL DEFAULT (datetime('now'))
        );
      `);
    },
    reset() {
      db.exec('DELETE FROM tasks; DELETE FROM categories;');
      db.exec("INSERT INTO categories (id, name) VALUES (1, 'Учёба'), (2, 'Проект'), (3, 'Организация');");
    },
    save({ title, priority = 'medium', categoryId = 1, completed = false }) {
      const stmt = db.prepare(
        'INSERT INTO tasks (title, completed, priority, category_id) VALUES (?, ?, ?, ?)'
      );
      const info = stmt.run(title, completed ? 1 : 0, priority, categoryId);
      return this.getById(Number(info.lastInsertRowid));
    },
    update(id, changes) {
      const fields = [];
      const params = [];
      if (changes.title !== undefined) { fields.push('title = ?'); params.push(changes.title); }
      if (changes.completed !== undefined) { fields.push('completed = ?'); params.push(changes.completed ? 1 : 0); }
      if (changes.priority !== undefined) { fields.push('priority = ?'); params.push(changes.priority); }
      if (changes.categoryId !== undefined) { fields.push('category_id = ?'); params.push(changes.categoryId); }
      if (fields.length === 0) return this.getById(id);

      params.push(id);
      const info = db.prepare(`UPDATE tasks SET ${fields.join(', ')} WHERE id = ?`).run(...params);
      return info.changes > 0 ? this.getById(id) : null;
    },
    getById(id) {
      const row = db
        .prepare('SELECT id, title, completed, priority, category_id AS categoryId, created_at AS createdAt FROM tasks WHERE id = ?')
        .get(id);
      return mapRow(row);
    },
    list(filters = {}) {
      const { sql, params } = buildTasksQuery(filters);
      return db.prepare(sql).all(...params).map(mapRow);
    },
  };
}
