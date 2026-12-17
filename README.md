# Studium-Dashboard

Ein Programm für die Kommandozeile, das zwei Studienziele im B. Sc. Cyber Security verfolgt: das Studium in einem Jahr abzuschließen und einen Notendurchschnitt von 2,5 oder besser zu erreichen. Das Projekt entstand im Modul "Objektorientierte und funktionale Programmierung mit Python" (DLBDSOOFPP01_D) an der IU Internationalen Hochschule.

## Voraussetzungen

- Python 3.9 oder neuer (getestet mit Python 3.14)
- Git, um das Repository herunterzuladen
- Es werden keine zusätzlichen Pakete benötigt.

## Installation und Start

1. Repository herunterladen:

   ```
   git clone https://github.com/studyidrisissa/studium-dashboard.git
   ```

2. In den Projektordner wechseln:

   ```
   cd studium-dashboard
   ```

3. Programm starten (unter Windows `python`, unter macOS und Linux `python3`):

   ```
   python main.py
   ```

## Bedienung

Nach dem Start erscheint ein Menü:

- **1 - Dashboard anzeigen:** zeigt Fortschritt und Notendurchschnitt im Vergleich zu den Zielen.
- **2 - Modul hinzufügen:** fragt Semester, Modulname, ECTS, Prüfungstyp, Datum und optional die Note ab.
- **0 - Speichern und beenden:** schreibt alle Daten in die Datei `studium.json`.

Beim nächsten Start werden die gespeicherten Daten automatisch geladen.

## Projektstruktur

| Datei | Inhalt |
|---|---|
| `modelle.py` | Klassen Studiengang, Semester, Modul, Prüfungsleistung und Enum Pruefungstyp |
| `dashboard.py` | Klasse Dashboard: Ausgabe der Übersicht |
| `datenverwaltung.py` | Klasse Datenverwaltung: Speichern und Laden als JSON |
| `main.py` | Klasse Hauptprogramm: Menü und Programmstart |