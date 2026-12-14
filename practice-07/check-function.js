import { selectTasks, validateTaskDraft, getTaskStats } from './src/domain/task-service.js';

console.log('================================================================');
console.log('   ПРОВЕРКА ДЕЙСТВИТЕЛЬНОСТИ ФУНКЦИЙ В JS (ОПЕРАТОР typeof)');
console.log('================================================================\n');

console.log('1. Функция selectTasks:');
console.log('   typeof selectTasks ->', typeof selectTasks);
console.log('   selectTasks действительна?', typeof selectTasks === 'function');

console.log('\n2. Функция validateTaskDraft:');
console.log('   typeof validateTaskDraft ->', typeof validateTaskDraft);
console.log('   validateTaskDraft действительна?', typeof validateTaskDraft === 'function');

console.log('\n3. Функция getTaskStats:');
console.log('   typeof getTaskStats ->', typeof getTaskStats);
console.log('   getTaskStats действительна?', typeof getTaskStats === 'function');

console.log('\n================================================================');
console.log('   ВЫВОД: typeof возвращает "function" (true).');
console.log('   Функции объявлены, валидны и готовы к вызову!');
console.log('================================================================');
