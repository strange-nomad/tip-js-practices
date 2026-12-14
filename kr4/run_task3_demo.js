// Демонстрация Задания 3 КР4: генерация SQL, подключение к БД из Задания 2 и вывод таблицы
import fs from 'node:fs';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';
import { buildTasksQuery } from '../practice-12/src/query-builders.js';

// 1. Генерируем SQL-запрос и параметры
const filters = { completed: false };
const { sql, params } = buildTasksQuery(filters);

console.log('[query-builders] Входной фильтр:', JSON.stringify(filters));
console.log('[SQL]:', sql);
console.log('[PARAMS]:', JSON.stringify(params));

// 2. Подключаемся к БД из Задания 2 (practice-11/tasks.db)
const dbPath = path.resolve('practice-11/tasks.db');
const isNewDb = !fs.existsSync(dbPath);
const db = new DatabaseSync(dbPath);

if (isNewDb) {
  db.exec(fs.readFileSync(path.resolve('practice-11/01_schema.sql'), 'utf-8'));
  db.exec(fs.readFileSync(path.resolve('practice-11/02_seed.sql'), 'utf-8'));
}

// 3. Выполняем сгенерированный запрос и выводим результат в виде таблицы
const rows = db.prepare(sql).all(...params);
console.log('\n[РЕЗУЛЬТАТ ВЫПОЛНЕНИЯ ЗАПРОСА ИЗ БД]:');
console.table(rows);

db.close();
