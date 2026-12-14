// Демонстрация Задания 3 КР4: динамическая генерация SQL-запроса с фильтром
import { buildTasksQuery } from '../practice-12/src/query-builders.js';

const filters = { completed: false };
const { sql, params } = buildTasksQuery(filters);

console.log('[query-builders] Входной фильтр:', JSON.stringify(filters));
console.log('[SQL]:', sql);
console.log('[PARAMS]:', JSON.stringify(params));
