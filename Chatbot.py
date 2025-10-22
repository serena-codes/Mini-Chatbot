import requests
import random
import time

# Lokale Witzliste als Fallback
lokale_witze = [
    "Was ist orange und läuft durch den Wald? Eine Wanderine!",
    "Warum können Geister nicht lügen? Weil man durch sie hindurchsehen kann!",
    "Was macht ein Pirat am Computer? Er drückt die Enter-Taste!",
    "Warum ging der Pilz auf die Party? Weil er ein Champignon war!",
    "Was ist der Lieblingstanz von Chemikern? Die Mol-Küle!"
]

# API-Witz mit Wiederholungsversuchen

def witz_von_witzapi(max_versuche=3):
    url = "https://witzapi.de/api/joke/?limit=1"
    for versuch in range(max_versuche):
        try:
            response = requests.get(url, timeout=5)
            daten = response.json()
            if daten and "text" in daten[0]:
                print("(Witz von WitzAPI.de)")
                return daten[0]["text"]
        except:
            time.sleep(1)
    print("(Witz aus lokaler Liste – API nicht verfügbar)")
    return random.choice(lokale_witze)

# Eingabeprüfung für ja/nein/j/n
def ist_ja(antwort):
    return antwort.lower() in ["ja", "j"]

def ist_nein(antwort):
    return antwort.lower() in ["nein", "n"]

# Hauptfunktion des Chatbots
def mini_chatbot():
    print("🤖 Hallo! Ich bin dein kleiner Chatbot.")
    name = input("Wie heißt du? ")
    print(f"Schön, dich kennenzulernen, {name}! 🌟")
    print("Ich hoffe, du hattest heute einen guten Tag.")

    mood = input("Wie fühlst du dich gerade? ")
    if "müde" in mood.lower():
        print("Dann wird es Zeit für ein bisschen Ruhe. Schlaf gut und träum was Schönes! 😴")
    elif "gut" in mood.lower() or "glücklich" in mood.lower():
        print("Das freut mich sehr! Du strahlst heute richtig. ✨")
    else:
        print("Danke fürs Teilen. Morgen wird ein neuer Tag – mit neuen Chancen! 🌅")

    # Früher Einstieg: Wenn Benutzer schon „witz“ erwähnt
    if "witz" in mood.lower() or "witze" in mood.lower():
        print("\nDu hast Witze erwähnt – ich bin bereit! 😄")
        print(witz_von_witzapi())

    print("\nSoll ich dir einen Witz erzählen? (ja/j/nein/n)")
    antwort = input()
    while ist_ja(antwort):
        print("\n😄 Okay, hier kommt einer!")
        print(witz_von_witzapi())
        print("\nMöchtest du noch einen hören? (ja/j/nein/n)")
        antwort = input()

    print("Alles klar! Ich bin jederzeit bereit für ein bisschen Spaß. 😊")
    print("Dann bis zum nächsten Gespräch – ich warte hier auf dich mit frischen Witzen und guter Laune! 🤖🎉")

# Start
if __name__ == "__main__":
    mini_chatbot()
