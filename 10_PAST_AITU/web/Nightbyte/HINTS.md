# Подсказки — Nightbyte (Web, Flask)

Условие: «найди, что скрывает press-аккаунт». Есть бот (`app/bot.py`), роли (`role` по умолчанию `player`).

1. Читай `app/api.py`, `app/models.py`, `app/auth.py`, `app/bot.py`, шаблоны в `app/templates/`.
2. Смотри, какие роли есть и где проверяется доступ. Где `player` НЕ должен иметь доступа, а проверка слабая? (broken access control / IDOR).
3. Что делает `bot.py`? Если бот открывает твою ссылку под привилегированным аккаунтом — это путь к XSS/CSRF или краже сессии (08_PAYLOADS/03_XSS.md).
4. «live_capsule», «market», «support» — поизучай эти маршруты, что-то из них отдаёт лишнее.
5. Локально: `docker compose up`, регистрируйся игроком, пробуй достучаться до press-функций.

Темы: broken access control, IDOR, XSS на бота.
