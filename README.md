# Скрипт для анализа данных

Скрипт анализирует данные в формате csv и выводит отчет в формате таблицы.

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python main.py -f <file> -r <report>
```

## Параметры

- `-f`, `--file` - файлы с данными
- `-r`, `--report` - тип отчета

## Типы отчетов

- `average-rating` - средний рейтинг по брендам

## Функционал

- Проверка на наличие файлов
- Проверка на валидность файлов
- Проверка на вид отчета

## Пример

```bash
python main.py -f products1.csv products2.csv -r average-rating
```

![alt text](example.png)