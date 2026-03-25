# Blogicum

`Blogicum` — это платформа для ведения блога на Django. В проекте есть
профили пользователей, создание и редактирование публикаций, комментарии,
пагинация, кастомные страницы ошибок, загрузка изображений, а также
администрирование через панель Django.

## Стек

- Python
- Django
- SQLite
- Pytest

## Структура проекта

Точка входа Django находится внутри папки `blogicum/`:

```text
django_sprint4-main/
  blogicum/
    manage.py
```

Из-за этого из корня репозитория команды нужно запускать так:

```bat
python blogicum\manage.py <команда>
```

Либо можно сначала перейти в папку `blogicum/` и использовать короткие
команды:

```bat
cd blogicum
python manage.py <команда>
```

## Быстрый запуск

Открой `cmd` в корне репозитория и выполни:

```bat
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python blogicum\manage.py migrate
python blogicum\manage.py runserver
```

Если на Windows команда `pip install -r requirements.txt` упадёт из-за ошибки
с сертификатом, используй такой вариант:

```bat
python -m pip install -r requirements.txt --cert venv\Lib\site-packages\pip\_vendor\certifi\cacert.pem
```

После запуска проект будет доступен по адресу:

```text
http://127.0.0.1:8000/
```

## Если ты уже в папке с `manage.py`

Тогда можно запускать короткие команды:

```bat
python manage.py migrate
python manage.py runserver
```

## Админка

Чтобы создать суперпользователя, выполни:

```bat
python blogicum\manage.py createsuperuser
```

После этого админка будет доступна по адресу:

```text
http://127.0.0.1:8000/admin/
```

## Загрузка фикстур

Если хочешь загрузить демонстрационные данные:

```bat
cd blogicum
python manage.py loaddata db.json
```

## Тесты

Запуск всех тестов Практикума из корня репозитория:

```bat
python -m pytest tests -q
```

## Полезные заметки

- В проекте установлен часовой пояс `Europe/Moscow`.
- Все отправленные письма сохраняются в папку `blogicum/sent_emails/`.
- Загруженные медиафайлы сохраняются в `blogicum/media/`.
