// Маршрут проверки здоровья (Healthcheck) для Docker / Kubernetes
export function getHealthPayload({ database = 'connected' } = {}) {
  const mem = process.memoryUsage();
  return {
    status: 'ok',
    database,
    uptimeSec: Number(process.uptime().toFixed(2)),
    memoryMb: Number((mem.rss / 1024 / 1024).toFixed(2)),
    timestamp: new Date().toISOString(),
  };
}

export function createHealthRouter(options = {}) {
  return (req, res) => {
    const payload = getHealthPayload(options);
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
    res.end(JSON.stringify({ data: payload }, null, 2));
  };
}
