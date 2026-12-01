#!/usr/bin/env python3
"""web_recon.py — первая разведка Web-задачи одной командой.

Делает за тебя рутину: заголовки, cookies, комментарии и подсказки в HTML,
robots.txt / .git / типовые пути, формы, параметры, признаки стека и быстрый
безопасный тест на отражение ввода (reflected) и SQL-ошибку.

ТОЛЬКО по разрешённой задаче ITFest.

  python3 web_recon.py http://TARGET/
  python3 web_recon.py http://TARGET/page?id=1 --sqli --xss
"""
import argparse, re, sys, urllib.parse as up
try:
    import requests
except ImportError:
    sys.exit("pip install requests (или активируй .venv)")
requests.packages.urllib3.disable_warnings()

COMMON = ["robots.txt", "sitemap.xml", ".git/HEAD", ".git/config", ".env", "flag",
          "flag.txt", "admin", "login", "api", "backup", "backup.zip", ".htaccess",
          "config.php", "index.php.bak", "app.py", "source", "debug", "phpinfo.php",
          "server-status", ".DS_Store", "www.zip", "dump.sql"]
SQLI = ["'", "1'", "1 OR 1=1", "'\"`"]
SQL_ERR = re.compile(r"SQL syntax|mysql_|ORA-\d|SQLite|psql|syntax error|Warning.*pg_|Unclosed quotation", re.I)
XSS = "xsst3st<b>"


def get(s, url, **k):
    try:
        return s.get(url, timeout=8, verify=False, allow_redirects=True, **k)
    except Exception as e:
        return None


def banner(t):
    print(f"\n\033[1;36m== {t} ==\033[0m")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("url")
    p.add_argument("--sqli", action="store_true", help="пробный тест SQL-ошибки по параметрам")
    p.add_argument("--xss", action="store_true", help="пробный тест отражения ввода")
    p.add_argument("--cookie", default="")
    a = p.parse_args()
    s = requests.Session()
    s.headers["User-Agent"] = "Mozilla/5.0 ctf"
    if a.cookie:
        s.headers["Cookie"] = a.cookie
    base = a.url
    r = get(s, base)
    if r is None:
        sys.exit("Не достучался до цели.")

    banner("Статус и заголовки")
    print(f"{r.status_code} {r.url}")
    for h in ("Server", "X-Powered-By", "Set-Cookie", "Location", "Content-Type",
              "WWW-Authenticate", "X-Flag", "X-Hint"):
        if h in r.headers:
            print(f"  {h}: {r.headers[h]}")
    for c in r.cookies:
        print(f"  cookie {c.name}={c.value}")
        if c.value.startswith("eyJ"):
            print("    ^ похоже на JWT/base64 — разбери (08_PAYLOADS/05_JWT_AUTH.md)")

    html = r.text
    banner("Подсказки в HTML")
    for m in re.findall(r"<!--(.*?)-->", html, re.S)[:10]:
        print("  коммент:", m.strip()[:160])
    for m in re.findall(r"(?i)(TODO|FIXME|password|secret|flag|api[_-]?key|debug)[\"':=\s].{0,60}", html)[:10]:
        print("  слово:  ", m.strip()[:160])
    for f in re.findall(r"f13\{[^}]*\}|flag\{[^}]*\}", html):
        print("  \033[1;32mФЛАГ в HTML:", f, "\033[0m")

    banner("Скрипты и возможные эндпоинты")
    for u in sorted(set(re.findall(r'(?:href|src|action)\s*=\s*["\']([^"\'>\s]+)', html) + re.findall(r'(?:fetch\(|url:\s*)["\']([^"\']+)', html)))[:25]:
        print("  ", u)

    banner("Формы")
    for form in re.findall(r"<form.*?</form>", html, re.S | re.I)[:5]:
        act = (re.search(r'action=["\']?([^"\'>\s]+)', form) or [None, "(текущий url)"])[1]
        meth = (re.search(r'method=["\']?(\w+)', form, re.I) or [None, "GET"])[1].upper()
        fields = re.findall(r'name=["\']?([^"\'>\s]+)', form)
        print(f"  {meth} {act}  поля: {', '.join(fields)}")

    banner("Типовые пути")
    for path in COMMON:
        rr = get(s, up.urljoin(base, path))
        if rr is not None and rr.status_code not in (404, 403) and rr.text.strip():
            tag = "  "
            if "git" in path and ("ref:" in rr.text or rr.text.startswith("[core]")):
                tag = "\033[1;32m!!\033[0m"
            print(f"  {rr.status_code} {path} ({len(rr.content)} b) {tag}")
            if re.search(r"f13\{[^}]*\}|flag\{[^}]*\}", rr.text):
                print("     \033[1;32mФЛАГ:", re.search(r"(f13|flag)\{[^}]*\}", rr.text).group(0), "\033[0m")

    params = dict(up.parse_qsl(up.urlparse(base).query))
    if (a.sqli or a.xss) and not params:
        print("\n(нет GET-параметров для тестов — укажи url с ?param=1)")
    if params and a.sqli:
        banner("Проба SQL-ошибки (не эксплойт, только индикатор)")
        for k in params:
            for pay in SQLI:
                q = dict(params); q[k] = pay
                rr = get(s, base.split("?")[0] + "?" + up.urlencode(q))
                if rr and SQL_ERR.search(rr.text):
                    print(f"  \033[1;33m{k}={pay!r} -> SQL-ошибка! смотри 08_PAYLOADS/01_SQLI.md\033[0m")
                    break
    if params and a.xss:
        banner("Проба отражения (reflected XSS)")
        for k in params:
            q = dict(params); q[k] = XSS
            rr = get(s, base.split("?")[0] + "?" + up.urlencode(q))
            if rr and XSS in rr.text:
                print(f"  \033[1;33m{k} отражается без экранирования -> проверь XSS (08_PAYLOADS/03_XSS.md)\033[0m")

    print("\nДальше: открой исходник (Ctrl+U), DevTools→Network, и нужный файл 08_PAYLOADS/.")


if __name__ == "__main__":
    main()
