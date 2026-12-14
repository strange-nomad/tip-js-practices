-- Выборка невыполненных задач с высоким приоритетом, отсортированных по дате создания
SELECT
  t.id,
  t.title,
  t.priority,
  c.name AS category,
  t.completed,
  t.created_at
FROM tasks AS t
JOIN categories AS c ON c.id = t.category_id
WHERE t.completed = 0
  AND t.priority = 'high'
ORDER BY t.created_at ASC;
