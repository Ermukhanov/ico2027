# Подсказки — Bring The Snake (Pwn, Python)

Дано: `dist/server.py` — «менеджер змей», кэширует через `bytearray` и ctypes-указатель.

1. Читай класс `Buffer`: `write(offset,value)` и `read(offset)` проверяют `0 <= offset < size`. Но что делает `resize`?
2. Указатель `self.ptr` получен один раз через `PyByteArray_AsString`. Что будет с ним после `resize`/`extend`? У bytearray при росте **буфер переезжает в памяти**, а `ptr` остаётся старым → чтение/запись по «висячему» указателю = OOB в куче Python.
3. Цель: через OOB read утечь адреса/данные, через OOB write испортить соседние объекты и добраться до флага (`dist/flag.txt`) или получить выполнение.
4. Запусти локально: `python3 dist/server.py`, поиграй с Prepare/Grow/Write/Read, построй примитив чтения и записи по произвольному смещению.
5. Шаблоны и приёмы — `08_PAYLOADS/07_PWN_SNIPPETS.md`. Тут не классический стек, а heap/объекты Python — думай про layout объектов.

Темы: Python bytearray internals, ctypes arbitrary read/write, heap grooming.
