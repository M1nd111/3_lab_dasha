# 1. Создайте папку проекта и перейдите в неё
```mkdir social_ads_project```
```cd social_ads_project```

# 2. Создайте виртуальное окружение
```python -m venv venv```

# 3. Активируйте виртуальное окружение
# На Linux / macOS:
```source venv/bin/activate```
# На Windows:
```venv\Scripts\activate```

# 4. Установите нужные пакеты
```pip install Django>=5.0,<6.0 psycopg2-binary```

# 5. Создайте структуру проекта Django (если её ещё нет)
```django-admin startproject social_ads_project .```
# Внимание: точка в конце важна — проект создастся в текущей папке

# 6. Создайте приложение ads_app (если его ещё нет)
```python manage.py startapp ads_app```

# 7. Выполните миграции базы данных
```python manage.py migrate```

# 8. Поместите файл Social_Network_Ads.csv в корень проекта
# (рядом с manage.py). Убедитесь, что он там лежит.

# 9. Загрузите данные из CSV в базу данных
```python manage.py load_ads_data```

# Вы должны увидеть сообщение:
# "Данные успешно загружены! 400 пользователей и объявлений добавлено."

# 10. Запустите локальный сервер
```python manage.py runserver```

# 11. Откройте браузер и перейдите по адресу:
# http://127.0.0.1:8000/
