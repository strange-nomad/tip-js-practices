import test from 'node:test';
import assert from 'node:assert/strict';
import { DatabaseSync } from 'node:sqlite';
import { createDbStore } from '../src/store.js';

const db = new DatabaseSync(':memory:');
const store = createDbStore(db);
store.init();

test.beforeEach(() => {
  // Сброс таблиц перед каждым тестом для изоляции состояния БД
  store.reset();
});

test('Store.save сохраняет задачу в БД и возвращает её при чтении', () => {
  const saved = store.save({ title: 'Интеграционный тест БД', priority: 'high', categoryId: 2 });
  assert.ok(saved.id > 0);
  assert.equal(saved.completed, false);

  const loaded = store.getById(saved.id);
  assert.deepEqual(loaded, saved);
});

test('Store.update обновляет статус и приоритет задачи в БД', () => {
  const created = store.save({ title: 'Проверить обновление', priority: 'low', categoryId: 1 });
  const updated = store.update(created.id, { completed: true, priority: 'high' });

  assert.equal(updated.completed, true);
  assert.equal(updated.priority, 'high');
  assert.equal(store.getById(created.id).completed, true);
});

test('Store.list использует динамический фильтр completed = false', () => {
  store.save({ title: 'Активная задача', priority: 'high', categoryId: 1, completed: false });
  store.save({ title: 'Завершённая задача', priority: 'low', categoryId: 1, completed: true });

  const active = store.list({ completed: false });
  assert.equal(active.length, 1);
  assert.equal(active[0].title, 'Активная задача');
});
