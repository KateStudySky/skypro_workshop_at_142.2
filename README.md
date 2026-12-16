# Воркшоп по автоматизации тестирования

Общий репозиторий автотестов: pytest + requests + Allure + GitHub Actions.

## Быстрый старт

```bash
git clone <ссылка-на-репозиторий>
cd skypro_workshop_at_142.2
pip install -r requirements.txt
```

## Что нужно сделать

1. Создать ветку `фамилия_ддмм`, например `ivanov_2305`:

   ```bash
   git checkout -b ivanov_2305
   ```

2. Написать один новый тест в папке `test/`, например `test/ivanov_completed_test.py`.
3. Проверить стиль локально:

   ```bash
   flake8 test/
   ```

4. Запустить тесты:

   ```bash
   pytest -s -v
   ```

5. Закоммитить и запушить ветку:

   ```bash
   git add test/ivanov_completed_test.py
   git commit -m "Add test for task"
   git push -u origin ivanov_2305
   ```

6. Открыть вкладку **Actions**, дождаться прогона и создать pull request в `main`.
   В PR приложить ссылку на прогон в Actions по своей ветке.

## Правила

- Не трогать `.github/`, `pytest.ini`, `requirements.txt` и чужие тесты.
- Один студент — один файл с тестом.
- Красные PR не принимаются.
- Влить изменения в `main` можно только через PR и только с зелёными тестами.

## CI: что и когда запускается

| Событие | Что запускается |
|---|---|
| Пуш в любую ветку | `lint.yml` — flake8, проверка стиля |
| PR в `main` | `lint.yml` + `tests.yml` — тесты блокируют мердж |
| Пуш в `main` после мерджа | `tests.yml` + публикация Allure-отчёта на GitHub Pages |

- Отчёт Allure также сохраняется артефактом в каждом прогоне `Tests`: вкладка **Actions** → нужный прогон → артефакт `allure-report`.
- Любой workflow можно запустить вручную кнопкой **Run workflow** на вкладке **Actions**.

## Полезные ссылки

- [pytest](https://docs.pytest.org/)
- [requests](https://requests.readthedocs.io/)
- [Faker](https://faker.readthedocs.io/)
- [Allure pytest](https://docs.qameta.io/allure-report/frameworks/python/pytest/)
- [flake8](https://flake8.pycqa.org/en/latest/)
- [Как создать pull request](https://docs.github.com/en/pull-requests)
- [Про GitHub Actions](https://docs.github.com/en/actions)
- [Защита веток](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
