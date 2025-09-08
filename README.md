## Дипломный проект. Задание 3: UI-тесты сервиса Stellar Burger
<hr>

## Студент: Олег Шипулев

## <h>Когорта: #26</h>
<hr>

## <h>Инструкция по запуску:</h>

### <h>1. Установите зависимости:</h>

> pip install -r requirements.txt</h>

### <h>2. Запустить все тесты:</h>

> pytest -v

### <h>3. Посмотреть отчет по прогону html</h>

> allure serve allure_results


<hr>

<h3 align="left" style="color:green">Файлы проекта и описание:</h3>

| Название файла                   | Содержание файла                                  |
|----------------------------------|---------------------------------------------------|
| locators.dir                     | Директория с локаторами                           |
| auth_page_locators.py            | Локаторы для авторизации                          |
| main_functional_page_locators.py | Локаторы для основной функциональности            |
| order_feed_page_locators.py      | Локаторы для Ленты заказов                        |
| pages.dir                        | Директория с page objects                         |
| auth_page.py                     | Файл с классов страницы авторизации               |
| base_page.py                     | Файл с классом базовой страницы                   |
| main_functional_page.py          | Файл с классом страницы основной функциональности |
| order_feed_page.py               | Файл с классом страницы Ленты заказов             |
| tests.dir                        | Директория с тестами                              |
| test_main_functional.py          | Тесты основной функциональности                   |
| test_order_feed.py               | Тесты Ленты заказов                               |
| conftest.py                      | Фикстуры                                          |
| curl.py                          | Файл с URL                                        |
| data.py                          | Файл с данными для авторизации                    |
| requirements.txt                 | Файл с зависимостями                              |
| allure_results.dir               | Папка с отчетами Allure                           |

<hr>

<h3 align="left" style="color:green">Список тестов:</h3>

**Основная функциональность**

1. test_transit_to_constructor - Переход по клику на Конструктор открывает раздел Конструктор
2. test_transit_to_order_feed - Переход по клику на раздел Лента заказов
3. test_click_on_ingredient_details_show - При нажатии на ингредиент, появляется окно с деталями
4. test_click_on_cross_close_btn - Всплывающее окно закрывается кликом по крестику
5. test_counter_raise_when_add_ingredient - Счетчик ингредиента растет, при добавлении его в заказ

**Лента заказов**

6. test_create_order_raise_all_time_counter - Создание заказа увеличивает счетчик за все время
7. test_create_order_raise_today_counter - Создание заказа увеличивает счетчик за все время
8. test_create_order_id_displaying_in_progress_screen - После создания заказа его номер появляется в разделе "В работе"
