// Структурированный JSON-логгер для production-среды
export function createLogger({ service = 'tip-api', level = 'info' } = {}) {
  const write = (lvl, message, meta = {}) => {
    const entry = {
      time: new Date().toISOString(),
      level: lvl,
      service,
      message,
      ...meta,
    };
    console.log(JSON.stringify(entry));
  };

  return {
    info: (msg, meta) => write(level, msg, meta),
    error: (msg, meta) => write('error', msg, meta),
  };
}

export function requestLogger(logger = createLogger()) {
  return (req, res, next) => {
    const start = Date.now();
    res.on('finish', () => {
      logger.info('http_request', {
        method: req.method,
        url: req.url,
        status: res.statusCode,
        durationMs: Date.now() - start,
      });
    });
    if (typeof next === 'function') next();
  };
}
