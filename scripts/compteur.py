"""Met à jour le compteur de places de la page à partir des réservations Calendly.

Utilisation (à lancer à la main, il n'y a plus d'automatisation) :
    CALENDLY_TOKEN=xxxx python3 scripts/compteur.py
puis enregistrer et publier le fichier places-mentorat.json.

Sans token, on peut aussi modifier "reserved" directement dans places-mentorat.json.
"""
import json
import os
import sys
import urllib.parse
import urllib.request

USER = "https://api.calendly.com/users/5457beda-3454-4a32-af9b-7e10a73655fe"
EVENT_TYPE = "https://api.calendly.com/event_types/26418de1-422c-4013-a7ed-d7fbb902e32b"  # Appel de clarté
DEPUIS = "2026-12-01T00:00:00Z"
FICHIER = os.path.join(os.path.dirname(__file__), "..", "places-mentorat.json")


def get(url, token):
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + token})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def compter(token):
    q = urllib.parse.urlencode({"user": USER, "status": "active", "count": 100, "min_start_time": DEPUIS})
    url, n = "https://api.calendly.com/scheduled_events?" + q, 0
    while url:
        d = get(url, token)
        n += sum(1 for e in d["collection"] if e["event_type"] == EVENT_TYPE)
        url = d["pagination"].get("next_page")
    return n


def main():
    token = os.environ.get("CALENDLY_TOKEN")
    if not token:
        sys.exit("CALENDLY_TOKEN manquant : modifie places-mentorat.json à la main.")
    try:
        n = compter(token)
    except Exception as e:
        sys.exit(f"Calendly injoignable, compteur inchangé : {e}")
    with open(FICHIER) as f:
        data = json.load(f)
    data["reserved"] = n
    with open(FICHIER, "w") as f:
        json.dump(data, f)
    print("réservations :", n)


if __name__ == "__main__":
    main()
