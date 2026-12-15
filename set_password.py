import json
import hashlib
import getpass

pw = getpass.getpass("Notun password likho: ")
confirm = getpass.getpass("Abar likho: ")

if not pw:
    print("Password khali rakha jabe na.")
    raise SystemExit(1)
if pw != confirm:
    print("Dui bar mil hoy nai. Abar chesta koro.")
    raise SystemExit(1)

with open("config.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)

cfg["admin_password_sha256"] = hashlib.sha256(pw.encode()).hexdigest()

with open("config.json", "w", encoding="utf-8") as f:
    json.dump(cfg, f, indent=2, ensure_ascii=False)

print("Password update hoyeche. Server restart koro.")