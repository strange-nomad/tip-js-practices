// Демонстрация Задания 4 КР5: GET /api/health и структурированный JSON-лог
import http from 'node:http';
import { once } from 'node:events';
import { getHealthPayload } from '../practice-14/src/health.js';
import { createLogger } from '../practice-14/src/logger.js';

const logger = createLogger({ service: 'tip-pr14-api' });

const server = http.createServer((req, res) => {
  const start = Date.now();
  if (req.method === 'GET' && req.url === '/api/health') {
    const payload = { data: getHealthPayload({ database: 'connected' }) };
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
    res.end(JSON.stringify(payload, null, 2));
  } else {
    res.writeHead(404, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ error: 'NOT_FOUND' }));
  }

  logger.info('http_request', {
    method: req.method,
    url: req.url,
    status: res.statusCode,
    durationMs: Date.now() - start,
  });
});

server.listen(0, '127.0.0.1');
await once(server, 'listening');
const { port } = server.address();

const res = await fetch(`http://127.0.0.1:${port}/api/health`);
const body = await res.json();

console.log('\n[GET /api/health] HTTP', res.status);
console.log(JSON.stringify(body, null, 2));

server.close();
