from dashboard import Dashboard
from modelle import Modul, Pruefungsleistung, Pruefungstyp, Semester, Studiengang
from datenverwaltung import Datenverwaltung


class Hauptprogramm:
    """Startet das Programm und verbindet die einzelnen Klassen miteinander."""

    def start(self) -> None:
        """Legt Beispieldaten an und zeigt das Dashboard."""
        studiengang = Studiengang("B. Sc. Cyber Security", 6)
        semester = Semester(1, "01.10.2025")

        klausur = Pruefungsleistung(Pruefungstyp.KLAUSUR, "15.02.2026", 2.3)
        semester.modul_hinzufuegen(Modul("Statistik", 5, klausur))

        offen = Pruefungsleistung(Pruefungstyp.HAUSARBEIT, "30.03.2026")
        semester.modul_hinzufuegen(Modul("Programmierung", 5, offen))

        studiengang.semester_hinzufuegen(semester)
        Datenverwaltung().speichern(studiengang)
        Dashboard().zeige_uebersicht(Datenverwaltung().laden())


if __name__ == "__main__":
    Hauptprogramm().start()