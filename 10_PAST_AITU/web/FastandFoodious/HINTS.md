# Подсказки — FastandFoodious (Web, Go)

Цель: купить/посмотреть скрытый товар `vault-special`, его AssetPath = флаг (`/home/ctf/flag.txt`).

1. Читай `Foodious-dist/main.go` сверху донизу — вся логика там. Тесты вслепую не помогут.
2. При логине выдаётся cookie-сессия и `ProfileJWT`. Посмотри, как присваивается `role`.
3. Ключевое место — обработка «blob»: сервер берёт твой JSON, читает поля `access` и `pointer`, требует `access != "guest"` и `pointer` с префиксом `feed.`, потом делает `gjson.Get(liveCatalogDoc, pointer)`.
4. Идея: `pointer` — это путь по JSON (как `feed.items.0`). Можно ли увести путь к скрытому товару/vault? Это **JSON-pointer traversal** + подмена `access`.
5. Запусти локально: `docker compose up`, бей через curl по endpoint профиля/каталога, подбирай `pointer`.

Темы для гугла: "gjson path injection", "JSON pointer traversal", как устроены JWT (08_PAYLOADS/05_JWT_AUTH.md).
