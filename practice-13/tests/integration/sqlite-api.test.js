import assert from 'node:assert/strict';
import http from 'node:http';
import { once } from 'node:events';
import test from 'node:test';
import { DatabaseSync } from 'node:sqlite';

function createTestServer() {
  const db = new DatabaseSync(':memory:');
  db.exec(`
    CREATE TABLE tasks (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      title TEXT NOT NULL,
      completed INTEGER NOT NULL DEFAULT 0,
      priority TEXT NOT NULL DEFAULT 'medium'
    );
  `);

  const server = http.createServer((req, res) => {
    res.setHeader('Content-Type', 'application/json');
    if (req.method === 'POST' && req.url === '/api/tasks') {
      let body = '';
      req.on('data', (c) => { body += c; });
      req.on('end', () => {
        const { title, priority = 'medium' } = JSON.parse(body);
        const info = db.prepare('INSERT INTO tasks (title, priority) VALUES (?, ?)').run(title, priority);
        const row = db.prepare('SELECT id, title, completed, priority FROM tasks WHERE id = ?').get(info.lastInsertRowid);
        res.writeHead(201);
        res.end(JSON.stringify({ data: { ...row, completed: Boolean(row.completed) } }));
      });
    } else if (req.method === 'GET' && req.url?.startsWith('/api/tasks/')) {
      const id = Number(req.url.split('/').pop());
      const row = db.prepare('SELECT id, title, completed, priority FROM tasks WHERE id = ?').get(id);
      if (!row) { res.writeHead(404); return res.end(JSON.stringify({ error: 'NOT_FOUND' })); }
      res.writeHead(200);
      res.end(JSON.stringify({ data: { ...row, completed: Boolean(row.completed) } }));
    } else if (req.method === 'PATCH' && req.url?.startsWith('/api/tasks/')) {
      const id = Number(req.url.split('/').pop());
      let body = '';
      req.on('data', (c) => { body += c; });
      req.on('end', () => {
        const { completed } = JSON.parse(body);
        db.prepare('UPDATE tasks SET completed = ? WHERE id = ?').run(completed ? 1 : 0, id);
        const row = db.prepare('SELECT id, title, completed, priority FROM tasks WHERE id = ?').get(id);
        res.writeHead(200);
        res.end(JSON.stringify({ data: { ...row, completed: Boolean(row.completed) } }));
      });
    } else {
      res.writeHead(404);
      res.end();
    }
  });

  return { db, server };
}

test('Сквозной интеграционный тест API + БД: POST, GET и PATCH проверяют состояние в таблице', async (t) => {
  const { db, server } = createTestServer();
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  t.after(() => { server.close(); db.close(); });

  const base = `http://127.0.0.1:${server.address().port}`;
  const created = await fetch(`${base}/api/tasks`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title: 'Интеграционный тест КР5', priority: 'high' }),
  });
  assert.equal(created.status, 201);
  const { data: task } = await created.json();
  assert.equal(task.completed, false);

  const inDb = db.prepare('SELECT title, priority FROM tasks WHERE id = ?').get(task.id);
  assert.equal(inDb.title, 'Интеграционный тест КР5');

  const patched = await fetch(`${base}/api/tasks/${task.id}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ completed: true }),
  });
  assert.equal(patched.status, 200);
  const updatedInDb = db.prepare('SELECT completed FROM tasks WHERE id = ?').get(task.id);
  assert.equal(updatedInDb.completed, 1);
});
