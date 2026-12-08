# Flask CS50 – Übungsprojekt

[English](README.md) · **Deutsch**

Eine kleine Flask-Webanwendung, die mehrere Übungen im Stil von CS50 in einem Projekt zusammenführt. Sie zeigt Routing, Templates, Formulare, Sessions, SQLite-Abfragen, JSON-Antworten und eine einfache Suche im Browser.

## Funktionen

- Begrüßungsformular mit dynamisch gerendertem Template
- Anmeldeformular für Frosh IMs mit SQLite dahinter
- Übersicht der Anmeldungen mit Möglichkeit zum Abmelden
- Suche nach TV-Serien, die JSON für Ajax-Anfragen liefert
- Einfacher Login und Logout über Flask-Sessions
- Buchladen-Beispiel mit Warenkorb in der Session

## Tech Stack

- Python
- Flask
- SQLite
- HTML/Jinja-Templates
- CSS
- JavaScript für die asynchrone Suche

## Projektstruktur

```text
.
|-- app.py
|-- requirements.txt
|-- README.md          # Doku (Englisch)
|-- README.de.md       # Doku (Deutsch)
|-- froshims.db
|-- shows.db
|-- store.db
|-- static/
|   |-- cat.jpg
|   `-- styles.css
`-- templates/
    |-- layout.html
    |-- index.html
    |-- register.html
    |-- registrants.html
    |-- shows.html
    |-- books.html
    `-- cart.html
```

## Loslegen

### 1. Repository klonen

```powershell
git clone https://github.com/Maxi3010/flask_cs50.git
cd flask_cs50
```

### 2. Virtuelle Umgebung anlegen und aktivieren

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Abhängigkeiten installieren

```powershell
pip install -r requirements.txt
```

### 4. Anwendung starten

```powershell
flask --app app run --debug
```

Die App im Browser öffnen:

```text
http://127.0.0.1:5000
```

## Zu den Datenbanken

Das Projekt nutzt lokale SQLite-Dateien:

- `froshims.db` speichert die Sportanmeldungen
- `shows.db` enthält die Seriendaten für das Suchbeispiel
- `store.db` enthält die Buchdaten für das Warenkorb-Beispiel

Die Tabelle `registrants` legt die Anwendung beim Start automatisch an, falls es sie noch nicht gibt.

## Zweck

Ein Lernprojekt, um die Grundlagen von Flask mit kleinen, klar abgegrenzten Beispielen zu üben, angelehnt an die Webprogrammierungs-Übungen aus CS50.
