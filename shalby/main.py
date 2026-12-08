import argparse
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor
import pyfiglet
import requests 
from colorama import Fore, init


init(autoreset=True)

print_lock = threading.Lock()
words = [
    "admin", "administrator", "login", "logout", "register", "signup",
    "dashboard", "panel", "user", "users", "account", "accounts",
    "profile", "home", "index", "index.php", "index.html", "main", "default",
    "test", "tests", "testing", "dev", "development", "staging", "beta",
    "old", "new", "backup", "backups", "bak", "db", "database", "data",
    "sql", "dump", "config", "configuration", "conf", "settings", "setup",
    "install", "installer", "upload", "uploads", "download", "downloads",
    "files", "file", "images", "img", "css", "js", "scripts", "assets",
    "static", "media", "public", "private", "secure", "secured", "api",
    "v1", "v2", "rest", "graphql", "docs", "doc", "documentation", "help",
    "support", "about", "contact", "news", "blog", "forum", "search",
    "shop", "store", "cart", "cart.php", "checkout", "order", "orders",
    "payment", "includes", "include", "inc", "lib", "libs", "vendor", "src",
    "app", "application", "core", "system", "tmp", "temp", "cache", "logs",
    "log", "error", "errors", "debug", "console", "phpmyadmin", "pma",
    "mysql", "wp-admin", "wp-login.php", "wp-content", "wp-includes",
    "xmlrpc.php", "robots.txt", "sitemap.xml", ".git", ".env", ".htaccess",
    ".htpasswd", ".svn", ".DS_Store", "web.config", "config.json", "config.php",
    "backup.zip", "backup.sql", "db.sql", "info.php",
    "phpinfo.php", "server-status", "cgi-bin", "bin", "etc", "manager",
    "management", "root", "secret", "hidden", "portal", "webmail", "mail",
    "status", "health", "version", "readme", "README.md", "package.json",
]


def color_status(status_code):
    if status_code == 200:
        return Fore.GREEN
    if status_code in (301, 302):
        return Fore.YELLOW
    if status_code in (401, 403):
        return Fore.BLUE
    if status_code == 404:
        return Fore.RED
    return Fore.WHITE


def banner():
    os.system("cls" if os.name == "nt" else "clear")
    art = pyfiglet.figlet_format("shalby", font="larry3d")
    print(Fore.RED + art)
    time.sleep(3)


def load_wordlist(path):  
    result = []
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            w = line.strip()
            if w and not w.startswith("#"):
                result.append(w.lstrip("/"))
    return result


def check(url, word, delay, headers):  
    full_url = f"{url}/{word}"
    if delay > 0:  
        time.sleep(delay)
    try:
        r = requests.get(full_url, timeout=10, allow_redirects=False, headers=headers)  # NEW: headers
    except requests.RequestException as e:
        print("failed:", full_url, type(e).__name__)
        return
    
    color = color_status(r.status_code)
    padded = f"{full_url:<50}"
    with print_lock:
        print(Fore.CYAN + padded, color + str(r.status_code))


def scan(url, wordlist, threads, delay, headers):  
    with ThreadPoolExecutor(max_workers=threads) as executor:  
        futures = []
        for word in wordlist:  
            futures.append(executor.submit(check, url, word, delay, headers))
        for f in futures:
            f.result()


def main():
    
    parser = argparse.ArgumentParser(description="shalby - web directory fuzzer")
    parser.add_argument("-u", "--url", required=True, help="target url")
    parser.add_argument("-w", "--wordlist", help="wordlist file (default: built-in)")
    parser.add_argument("-t", "--threads", type=int, default=10, help="threads (default 10)")
    parser.add_argument("--delay", type=float, default=0, help="delay in seconds between requests")
    parser.add_argument("--user-agent", default="Mozilla/5.0", help="custom User-Agent")
    args = parser.parse_args()

    headers = {"User-Agent": args.user_agent}

    #
    if args.wordlist:
        try:
            wordlist = load_wordlist(args.wordlist)
        except OSError as e:
            print("can't read wordlist:", e)
            return
    else:
        wordlist = words

    url = args.url.strip().rstrip("/")
    url = url.replace("https://", "").replace("http://", "") 
    target = None
    for scheme in ("https://", "http://"):
        try:
            requests.get(scheme + url, timeout=5, allow_redirects=False, headers=headers)
            target = scheme + url
            break
        except requests.RequestException:
            continue
    if target is None:
        print("can't connect")
        return

    banner()
    try:
        scan(target, wordlist, args.threads,args.delay,headers)
    except KeyboardInterrupt:
        print(Fore.RED +"\n stop")
        os._exit(0)
    print(Fore.RED +"\n done")  
     


if __name__ == "__main__":  
    main()