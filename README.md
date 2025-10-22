# 🤖 Mini-Chatbot mit WitzAPI

Ein kleiner textbasierter Chatbot in Python, der mit dem Benutzer interagiert, die Stimmung abfragt und auf Wunsch Witze erzählt – entweder aus einer lokalen Liste oder direkt von der [WitzAPI.de](https://witzapi.de).

## Funktionen

- Begrüßt den Benutzer und fragt nach Name und Stimmung
- Reagiert empathisch auf die Stimmung
- Erzählt Witze auf Wunsch – mit API-Fallback zur lokalen Liste
- Wiederholbare Witzabfrage mit Eingabeprüfung

## Technologien

- Python 3
- `requests` für API-Zugriff
- Konsoleninteraktion (`input`, `print`)
- Fehlerbehandlung und Wiederholungsversuche

## Starten
```
python mini_chatbot.py
```
## Beispielausgabe
Soll ich dir einen Witz erzählen? (ja/j/nein/n)
ja

😄 Okay, hier kommt einer!
(Witz von WitzAPI.de)

Fährt ein Vampir alleine auf einem Tandem und wird von einem Polizisten angehalten. Der fragt: „Haben Sie was getrunken?“ Vampir: „Nur zwei Radler.“

Möchtest du noch einen hören? (ja/j/nein/n)
n

Alles klar! Ich bin jederzeit bereit für ein bisschen Spaß. 😊
Dann bis zum nächsten Gespräch – ich warte hier auf dich mit frischen Witzen und guter Laune! 🤖🎉

## 👩‍💻 Autor

Erstellt von Serena – mit viel Lernfreude 😄

## 📄 Lizenz

Dieses Projekt kann frei verwendet und angepasst werden – für Lernzwecke und Spaß.