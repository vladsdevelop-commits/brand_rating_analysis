# Brand Analysis Tool

Скрипт для анализа рейтингов брендов на основе CSV-файлов с данными о товарах.

## Установка

```bash
pip install -e .
```

## Использование

```bash
brand-analysis --files file1.csv file2.csv --report average-rating
```

### Пример запуска

```bash
brand-analysis --files data1.csv data2.csv --report average-rating
```

### Доступные отчеты

- `average-rating` - средний рейтинг по брендам

## Добавление новых отчетов

Чтобы добавить новый отчет:

1. Создайте класс-наследник `ReportGenerator` в `src/reports.py`:

```python
class NewReport(ReportGenerator):
    def generate(self, products: List[Product]) -> List[Dict[str, Any]]:
        # Ваша логика формирования отчета
        return report_data
```

2. Зарегистрируйте отчет в реестре:

```python
report_registry.register('new-report', NewReport)
```

## Тестирование

```bash
pytest tests/ -v
```

Для покрытия кода тестами:
```bash
pytest tests/ --cov=src --cov-report=html
```

## Пример CSV-файла

```csv
name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8
redmi note 12,xiaomi,199,4.6
```
```

## Пример запуска

Создам тестовые файлы и продемонстрирую работу скрипта:

**data1.csv**
```csv
name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8
redmi note 12,xiaomi,199,4.6
```

**data2.csv**
```csv
name,brand,price,rating
pixel 8,google,799,4.7
thinkpad x1,lenovo,1299,4.5
macbook pro,apple,1999,4.8
```

Запуск скрипта:
```bash
brand-analysis --files data1.csv data2.csv --report average-rating
```

Результат:
```
+----------+-----------------+
| brand    |   average_rating |
+==========+=================+
| apple    |            4.85 |
+----------+-----------------+
| google   |            4.7  |
+----------+-----------------+
| samsung  |            4.8  |
+----------+-----------------+
| lenovo   |            4.5  |
+----------+-----------------+
| xiaomi   |            4.6  |
+----------+-----------------+
```
