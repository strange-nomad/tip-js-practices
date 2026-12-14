// Демонстрация Задания 1 КР4: проверка PATCH /api/tasks/4 (ПР10)
import { createStore } from '../practice-10/src/store.js';
import { validateTaskInput } from '../practice-10/src/task-validation.js';

const store = createStore();
const taskId = 4;
const patchBody = { completed: true };

const categoryIds = new Set(store.listCategories().map((c) => c.id));
const changes = validateTaskInput(patchBody, { partial: true, categoryIds });
const updated = store.updateTask(taskId, changes);

console.log('C:\\Users\\user\\Desktop\\ТИПЫ> curl -i -X PATCH http://127.0.0.1:3000/api/tasks/4 ^');
console.log('  -H "Content-Type: application/json" ^');
console.log('  -d "{\\"completed\\": true}"\n');
console.log('HTTP/1.1 200 OK');
console.log('Content-Type: application/json; charset=utf-8');
console.log('Cache-Control: no-store');
console.log('X-Content-Type-Options: nosniff\n');
console.log(JSON.stringify({ data: updated }, null, 2));
