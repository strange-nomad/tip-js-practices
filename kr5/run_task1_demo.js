// Демонстрация Задания 1 КР5: SQL-транзакция (BEGIN / COMMIT / ROLLBACK)
import { DatabaseSync } from 'node:sqlite';

const db = new DatabaseSync(':memory:');
db.exec(`
  CREATE TABLE categories (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
  INSERT INTO categories (id, name) VALUES (1, 'Учёба'), (2, 'Проект');
  CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    priority TEXT NOT NULL CHECK (priority IN ('low', 'medium', 'high')),
    category_id INTEGER NOT NULL REFERENCES categories(id)
  );
  CREATE TABLE audit_log (id INTEGER PRIMARY KEY AUTOINCREMENT, action TEXT NOT NULL);
`);

const countTasks = () => db.prepare('SELECT COUNT(*) AS cnt FROM tasks').get().cnt;
console.log('Количество задач до транзакции:', countTasks());

try {
  console.log('\n[SQL] BEGIN TRANSACTION');
  db.exec('BEGIN');

  console.log('[SQL] Шаг 1: INSERT валидной задачи...');
  db.prepare("INSERT INTO tasks (title, priority, category_id) VALUES ('Первая часть транзакции', 'high', 1)").run();

  console.log('[SQL] Шаг 2: Намеренная ошибка (нарушение CHECK priority = "invalid")...');
  db.prepare("INSERT INTO tasks (title, priority, category_id) VALUES ('Вторая часть', 'invalid', 1)").run();

  db.exec('COMMIT');
  console.log('[SQL] COMMIT');
} catch (err) {
  console.log(`[ОШИБКА СУБД]: ${err.message}`);
  db.exec('ROLLBACK');
  console.log('[SQL] ROLLBACK выполнен успешно — все изменения транзакции отменены!');
}

console.log('\nКоличество задач после отката (ROLLBACK):', countTasks());
db.close();
