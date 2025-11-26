import time
import random
import requests

# LINKS ZAKO HAPA
LINKS = [
    "https://example.com/link1",
    "https://example.com/link2"
]

# NCHI UTAKAZOZIRUHUSU ROBOT KUBADILISHA
COUNTRIES = {
    "USA": {"Accept-Language": "en-US", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; USA)"},
    "Canada": {"Accept-Language": "en-CA", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; CA)"},
    "Germany": {"Accept-Language": "de-DE", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; DE)"},
    "Italy": {"Accept-Language": "it-IT", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; IT)"},
    "Brazil": {"Accept-Language": "pt-BR", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; BR)"},
    "Chile": {"Accept-Language": "es-CL", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; CL)"},
    "France": {"Accept-Language": "fr-FR", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; FR)"},
    "Tanzania": {"Accept-Language": "sw-TZ", "User-Agent": "Mozilla/5.0 (Linux; Android 10; TZ)"}
}

def robot_country_clicker():

    while True:
        # chagua nchi random
        country = random.choice(list(COUNTRIES.keys()))
        headers = COUNTRIES[country]

        # chagua link random
        link = random.choice(LINKS)

        print(f"[INFO] Clicking: {link} | COUNTRY: {country}")

        try:
            r = requests.get(link, headers=headers, timeout=15)
            print(f"[SUCCESS] Status: {r.status_code} | Location: {country}")
        except Exception as e:
            print(f"[ERROR] {e}")

        # delay ili kuiga mtu
        time.sleep(random.randint(5, 15))

if __name__ == "__main__":
    robot_country_clicker()
