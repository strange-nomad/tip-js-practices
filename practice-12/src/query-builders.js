// Динамическое построение параметризованного SQL-запроса выборки задач
export function buildTasksQuery(filters = {}) {
  const conditions = [];
  const params = [];

  if (typeof filters.completed === 'boolean') {
    conditions.push('completed = ?');
    params.push(filters.completed ? 1 : 0);
  }
  if (filters.priority) {
    conditions.push('priority = ?');
    params.push(filters.priority);
  }
  if (filters.categoryId !== undefined && filters.categoryId !== null) {
    conditions.push('category_id = ?');
    params.push(Number(filters.categoryId));
  }
  if (filters.q) {
    conditions.push('LOWER(title) LIKE ?');
    params.push(`%${String(filters.q).trim().toLowerCase()}%`);
  }

  const where = conditions.length > 0 ? ` WHERE ${conditions.join(' AND ')}` : '';
  const sql = `SELECT id, title, completed, priority, category_id AS categoryId, created_at AS createdAt FROM tasks${where} ORDER BY id ASC`;

  return { sql, params };
}
