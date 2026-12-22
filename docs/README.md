## Description
Считает периметр и площадь квадрата и круга



# Math formulas
## Area
- Circle: S = πR²
- Rectangle: S = ab
- Square: S = a²

## Perimeter
- Circle: P = 2πR
- Rectangle: P = 2a + 2b
- Square: P = 4a

## Functions
- `circle.area(r)` — площадь круга.
Example: `circle.area(2)`
- `circle.perimeter(r)` — длина окружности.
Example: `circle.perimeter(2)`
- `square.area(a)` — площадь квадрата.
Example: `square.area(3)`
- `square.perimeter(a)` — периметр квадрата.
Example: `square.perimeter(3)`

## History
- `8ba9aeb` — Добавлены circle.py и square.py.
- `d078c8d` — Добавил документацию в проект
- Добавлены Юнит тесты для квадрата и круга

## Unit tests

Тесты могут проверить:
- Площадь и периметр круга.
- Площадь и периметр квадрата.
- Нулевые радиус и сторона.

Чтоб тесты запустить:

`python -m unittest -v`