# AutoBuild PRO

## Запуск (PowerShell, в папке проекта)
    py -m pip install -r requirements.txt
    py main.py --catalog
    py main.py --sku LAP-01 --quantity 1 --promo STUDENT10
    py main.py --sku HDP-05 --quantity 2 --no-save
    py -m pytest -v
    py -m pytest --cov=shop --cov=store --cov=calculator --cov=main --cov-report=term-missing
    py -m ruff check .

## Отправка на GitHub
Создайте пустой репозиторий AutoBuild-PRO и замените USERNAME.

    git init
    git add .
    git commit -m "AutoBuild PRO initial"
    git branch -M main
    git remote add origin https://github.com/USERNAME/AutoBuild-PRO.git
    git push -u origin main

## Эксперимент FAILED → PASSED
1. В calculator.py замените `100 - percent` на `100 + percent`.
2. `git commit -am "break discount"`, `git push`. Сделайте скриншот красного workflow (вкладка Actions).
3. Верните минус, `git commit -am "fix discount"`, `git push`.
4. Сделайте скриншот зелёного workflow и ZIP в Artifacts.

## Ответы для защиты
- Почему 9 наушников дают ошибку: на складе 8, заказ не может превышать остаток.
- На какой сумме основан порог доставки (80 000 ₸): на сумме после скидки. Монитор за 90 000 ₸ доставляется бесплатно, а с VIP15 (76 500 ₸) уже платно.
- Почему повторяющиеся SKU суммируются: иначе 3 + 2 ноутбука прошли бы проверку при остатке 4.
- Что делает `needs`: релиз собирается только после успешных lint и tests.

## Улучшения сверх задания
Несколько товаров в одном заказе, `--out` для папки чеков, уникальные имена чеков, печать ₸ в Windows без настройки,
порог покрытия 85% прямо в CI, кэш pip, проверка всех версий Python даже при падении одной.
