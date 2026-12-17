import os

from dashboard import Dashboard
from datenverwaltung import Datenverwaltung
from modelle import Modul, Pruefungsleistung, Pruefungstyp, Semester, Studiengang


class Hauptprogramm:
    """Startet das Programm und verbindet die einzelnen Klassen miteinander."""

    def __init__(self) -> None:
        self.verwaltung = Datenverwaltung()
        self.dashboard = Dashboard()

    def _lade_oder_neu(self) -> Studiengang:
        """Lädt gespeicherte Daten oder legt einen neuen Studiengang an."""
        if os.path.exists(self.verwaltung.dateiname):
            return self.verwaltung.laden()
        return Studiengang("B. Sc. Cyber Security", 6)

    def _modul_eingeben(self, studiengang: Studiengang) -> None:
        """Fragt die Daten eines Moduls ab und fügt es dem Studiengang hinzu."""
        try:
            nummer = int(input("Semesternummer: "))
            name = input("Modulname: ")
            ects = int(input("ECTS: "))
            typ_text = input("Prüfungstyp (KLAUSUR/HAUSARBEIT/PRAESENTATION): ")
            typ = Pruefungstyp[typ_text.upper()]
            datum = input("Prüfungsdatum (TT.MM.JJJJ): ")
            note_text = input("Note (leer lassen, wenn noch offen): ")
            note = None
            if note_text != "":
                note = float(note_text.replace(",", "."))
                if note < 1.0 or note > 5.0:
                    raise ValueError("Note außerhalb von 1,0 bis 5,0")
        except (ValueError, KeyError):
            print("Ungültige Eingabe. Das Modul wurde nicht angelegt.")
            return

        semester = None
        for vorhanden in studiengang.semester:
            if vorhanden.nummer == nummer:
                semester = vorhanden
        if semester is None:
            startdatum = input("Startdatum des neuen Semesters (TT.MM.JJJJ): ")
            semester = Semester(nummer, startdatum)
            studiengang.semester_hinzufuegen(semester)

        pruefung = Pruefungsleistung(typ, datum, note)
        semester.modul_hinzufuegen(Modul(name, ects, pruefung))
        print("Modul hinzugefügt.")

    def start(self) -> None:
        """Zeigt das Menü, bis der Nutzer das Programm beendet."""
        studiengang = self._lade_oder_neu()
        while True:
            print()
            print("1 - Dashboard anzeigen")
            print("2 - Modul hinzufügen")
            print("0 - Speichern und beenden")
            wahl = input("Auswahl: ")
            if wahl == "1":
                self.dashboard.zeige_uebersicht(studiengang)
            elif wahl == "2":
                self._modul_eingeben(studiengang)
            elif wahl == "0":
                self.verwaltung.speichern(studiengang)
                print("Gespeichert. Bis bald!")
                break
            else:
                print("Ungültige Eingabe.")


if __name__ == "__main__":
    Hauptprogramm().start()