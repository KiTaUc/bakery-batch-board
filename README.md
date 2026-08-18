# Bakery Batch Board

Планирует производственные партии: автоматически рассчитывает начало подготовки и выпечки от времени готовности.

## Запуск

```bash
python src/bakery_batch_board.py plan examples/batches.json
```

Проверка: `python -m unittest discover -s tests -v`. Инструмент работает локально и не отправляет записи во внешние сервисы.
