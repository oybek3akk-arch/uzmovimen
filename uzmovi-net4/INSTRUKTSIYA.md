# Инструкция: выгрузка на GitHub и деплой на Railway

Проект — сайт на Django (`uzmovi-net4`). Ниже пошагово: как залить его на GitHub
и как задеплоить на Railway через Git.

Что уже сделано за тебя в этом архиве:
- `requirements.txt` — список зависимостей (Django, Pillow, gunicorn, whitenoise, dj-database-url, psycopg2-binary)
- `Procfile` — команды запуска для Railway (миграции + gunicorn)
- `railway.json` — конфиг билда для Railway
- `runtime.txt` — версия Python
- `.gitignore` — чтобы в репозиторий не попали venv, `db.sqlite3`, кэш и т.д.
- `configt/settings.py` — переписан под продакшн: `SECRET_KEY`, `DEBUG`,
  `ALLOWED_HOSTS` и база данных теперь берутся из переменных окружения,
  подключён WhiteNoise для раздачи статики.
- Удалены папки `muhit/` и `.venv/` (виртуальные окружения) и все `__pycache__` —
  их не нужно хранить в Git, они создаются заново на сервере.

---

## Шаг 1. Залить проект на GitHub

1. Установи Git, если его ещё нет: https://git-scm.com/downloads
2. Создай новый пустой репозиторий на GitHub (без README, без .gitignore —
   они уже есть в архиве): https://github.com/new
3. Открой терминал в папке проекта (там, где лежит этот файл и `manage.py`) и выполни:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/ТВОЙ_ЛОГИН/ИМЯ_РЕПОЗИТОРИЯ.git
git push -u origin main
```

Замени `ТВОЙ_ЛОГИН/ИМЯ_РЕПОЗИТОРИЯ` на свои данные.

---

## Шаг 2. Задеплоить на Railway через Git

1. Зайди на https://railway.app и авторизуйся через GitHub.
2. Нажми **New Project → Deploy from GitHub repo** и выбери свой репозиторий.
3. Railway сам определит, что это Python/Django-проект (Nixpacks), и начнёт билд
   по `requirements.txt`.
4. Добавь базу данных: в проекте нажми **+ New → Database → Add PostgreSQL**.
   Railway автоматически создаст переменную `DATABASE_URL` и подключит её к
   твоему сервису — код в `settings.py` уже настроен на неё.
   (Если базу не добавлять, проект будет пытаться использовать sqlite —
   для Railway это не подходит, т.к. диск не постоянный.)
5. Открой сервис → вкладка **Variables** и добавь переменные окружения:

   | Имя             | Значение                                   |
   |-----------------|---------------------------------------------|
   | `SECRET_KEY`    | любая длинная случайная строка               |
   | `DEBUG`         | `False`                                     |
   | `ALLOWED_HOSTS`  | `*` (или домен, который выдаст Railway)      |

   Секретный ключ можно сгенерировать так (Python):
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(50))"
   ```

6. Во вкладке **Settings → Networking** нажми **Generate Domain** — Railway
   выдаст публичный адрес вида `your-app.up.railway.app`.
7. Railway сам выполнит команды из `Procfile`:
   - `release: python manage.py migrate --noinput` — применит миграции БД;
   - `web: gunicorn configt.wsgi ...` — запустит сайт.
8. Собери статику. Проще всего добавить это тоже в `Procfile`
   (уже настроено через WhiteNoise, но если статика не подхватилась, добавь
   команду в `release`):
   ```
   release: python manage.py migrate --noinput && python manage.py collectstatic --noinput
   ```
9. Чтобы зайти в админку Django, создай суперпользователя. В Railway это
   делается через встроенный терминал сервиса (**⋮ → Command Palette → Shell**
   либо через `railway run`, если установлен Railway CLI):
   ```bash
   python manage.py createsuperuser
   ```

---

## Важно про медиафайлы (загруженные картинки/баннеры)

Файлы, которые загружаются через админку (папка `media/`), на Railway
**не сохраняются постоянно** — при каждом новом деплое диск пересоздаётся,
и загруженные файлы теряются. Для готового к работе сайта рекомендуется
подключить внешнее хранилище файлов, например:

- **Cloudinary** (проще всего для Django, есть готовый пакет `django-cloudinary-storage`)
- **AWS S3 / совместимые сервисы** (пакет `django-storages`)
- Либо Railway Volume (постоянный диск, подключается в Settings → Volumes) —
  подойдёт, если не нужен CDN, а важна только сохранность файлов.

Если сайт тестовый/учебный — можно ничего не менять и пользоваться как есть.

---

## Локальный запуск (для проверки перед деплоем)

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Открой http://127.0.0.1:8000/

---

## Если что-то не работает

- **Ошибка "DisallowedHost"** — проверь переменную `ALLOWED_HOSTS` в Railway.
- **Стили/картинки не грузятся (статика)** — проверь, что в `Procfile` есть
  `collectstatic`, и что WhiteNoise указан в `MIDDLEWARE` (в `settings.py`
  он уже добавлен).
- **Ошибка подключения к базе** — убедись, что в проекте Railway добавлен
  плагин PostgreSQL и переменная `DATABASE_URL` реально существует
  (вкладка Variables сервиса).
