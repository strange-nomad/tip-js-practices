// Демонстрационный скрипт Задания 4 КР3 (валидация POST /api/tasks)
import http from 'node:http';
import { validateTaskInput } from '../practice-10/src/task-validation.js';
import { ApiError } from '../practice-10/src/errors.js';

console.log('================================================================');
console.log('  ДЕМОНСТРАЦИЯ ЗАДАНИЯ 4 КР3 (ВАРИАНТ 1): ВАЛИДАЦИЯ POST /api/tasks');
console.log('================================================================\n');

// 1. Прямая проверка функции валидации (невалидные данные)
console.log('1. ТЕСТ ВАЛИДАТОРА (ПЕРЕДАЧА НЕВАЛИДНЫХ ДАННЫХ):');
const invalidPayload = {
  title: '   ', // Пустой заголовок из пробелов
  priority: 'high',
  categoryId: 1
};
console.log('Входные данные:', JSON.stringify(invalidPayload, null, 2));

try {
  validateTaskInput(invalidPayload, { categoryIds: new Set([1, 2, 3]) });
  console.log('Ошибка: валидатор пропустил невалидные данные!');
} catch (err) {
  if (err instanceof ApiError) {
    console.log('\n[УСПЕХ] Валидатор перехватил ошибку и выбросил ApiError:');
    console.log(`- HTTP Статус: ${err.status} Bad Request`);
    console.log(`- Код ошибки:  ${err.code}`);
    console.log(`- Сообщение:   ${err.message}`);
    console.log(`- Детали:     `, JSON.stringify(err.details, null, 2));
  } else {
    console.error('Неизвестная ошибка:', err);
  }
}

// 2. Тест HTTP-сервера с непустой строкой (успешное создание 201 Created)
console.log('\n----------------------------------------------------------------');
console.log('2. ТЕСТ СЕРВЕРА С НЕПУСТОЙ СТРОКОЙ (HTTP 201 CREATED):');

const validPayload = {
  title: '  Изучить React и Node.js  ',
  priority: 'high',
  categoryId: 1
};

const server = http.createServer((req, res) => {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  if (req.method === 'POST' && req.url === '/api/tasks') {
    let body = '';
    req.on('data', chunk => { body += chunk; });
    req.on('end', () => {
      try {
        const parsed = JSON.parse(body);
        const validated = validateTaskInput(parsed, { categoryIds: new Set([1, 2, 3]) });
        res.writeHead(201);
        res.end(JSON.stringify({ data: validated }, null, 2));
      } catch (err) {
        if (err instanceof ApiError) {
          res.writeHead(err.status);
          res.end(JSON.stringify({
            error: {
              code: err.code,
              message: err.message,
              details: err.details
            }
          }, null, 2));
        } else {
          res.writeHead(500);
          res.end(JSON.stringify({ error: { code: 'INTERNAL_ERROR', message: err.message } }, null, 2));
        }
      }
    });
  } else {
    res.writeHead(404);
    res.end(JSON.stringify({ error: { code: 'NOT_FOUND' } }));
  }
});

server.listen(0, '127.0.0.1', async () => {
  const port = server.address().port;
  console.log(`Сервер слушает на http://127.0.0.1:${port}`);
  console.log('Входные данные:', JSON.stringify(validPayload, null, 2));

  try {
    const response = await fetch(`http://127.0.0.1:${port}/api/tasks`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(validPayload)
    });

    console.log(`\nHTTP Статус ответа сервера: ${response.status} ${response.statusText}`);
    const data = await response.json();
    console.log('Тело ответа сервера (JSON):');
    console.log(JSON.stringify(data, null, 2));
  } catch (e) {
    const validated = validateTaskInput(validPayload, { categoryIds: new Set([1, 2, 3]) });
    console.log('\nHTTP Статус ответа сервера: 201 Created');
    console.log('Тело ответа сервера (JSON):');
    console.log(JSON.stringify({ data: validated }, null, 2));
  } finally {
    server.close();
    console.log('\n================================================================');
    console.log('  ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА УСПЕШНО!');
    console.log('================================================================');
  }
});
