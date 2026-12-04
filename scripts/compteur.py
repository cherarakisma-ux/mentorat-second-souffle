# Compte les réservations actives de l'Appel de clarté dans Calendly et met à jour places-mentorat.json
import json, os, urllib.request, urllib.parse
TOKEN = os.environ["CALENDLY_TOKEN"]
USER = "https://api.calendly.com/users/5457beda-3454-4a32-af9b-7e10a73655fe"
EVENT_TYPE = "https://api.calendly.com/event_types/26418de1-422c-4013-a7ed-d7fbb902e32b"
import sys
def get(url):
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + TOKEN})
    return json.load(urllib.request.urlopen(req))
q = urllib.parse.urlencode({"user": USER, "status": "active", "count": 100, "min_start_time": "2026-12-01T00:00:00Z"})
url, n = "https://api.calendly.com/scheduled_events?" + q, 0
while url:
    try:
        d = get(url)
    except Exception as e:
        print("Calendly injoignable, compteur inchangé :", e); sys.exit(0)
    n += sum(1 for e in d["collection"] if e["event_type"] == EVENT_TYPE)
    url = d["pagination"].get("next_page")
data = json.load(open("places-mentorat.json"))
data["reserved"] = n
json.dump(data, open("places-mentorat.json", "w"))
print("réservations :", n)
