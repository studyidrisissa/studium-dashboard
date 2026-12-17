import json
from dataclasses import asdict

from modelle import Modul, Pruefungsleistung, Pruefungstyp, Semester, Studiengang


class Datenverwaltung:
    """Speichert einen Studiengang als JSON-Datei und lädt ihn wieder."""

    def __init__(self, dateiname: str = "studium.json") -> None:
        self.dateiname = dateiname

    def speichern(self, studiengang: Studiengang) -> None:
        """Schreibt den gesamten Studiengang in die JSON-Datei."""
        daten = asdict(studiengang)
        with open(self.dateiname, "w", encoding="utf-8") as datei:
            json.dump(
                daten,
                datei,
                ensure_ascii=False,
                indent=4,
                default=lambda objekt: objekt.value,
            )

    def laden(self) -> Studiengang:
        """Liest die JSON-Datei und baut daraus den Studiengang wieder auf."""
        with open(self.dateiname, "r", encoding="utf-8") as datei:
            daten = json.load(datei)

        studiengang = Studiengang(daten["name"], daten["regelstudienzeit"])
        for sem_daten in daten["semester"]:
            semester = Semester(sem_daten["nummer"], sem_daten["startdatum"])
            for mod_daten in sem_daten["module"]:
                p = mod_daten["pruefungsleistung"]
                pruefung = Pruefungsleistung(
                    Pruefungstyp(p["typ"]), p["datum"], p["note"]
                )
                modul = Modul(mod_daten["name"], mod_daten["ects"], pruefung)
                semester.modul_hinzufuegen(modul)
            studiengang.semester_hinzufuegen(semester)
        return studiengang