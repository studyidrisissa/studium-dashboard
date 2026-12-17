from dataclasses import dataclass, field
from enum import Enum
from typing import Optional

class Pruefungstyp(Enum):
    KLAUSUR = "Klausur"
    HAUSARBEIT = "Hausarbeit"
    PRAESENTATION = "Präsentation"


@dataclass  
class Pruefungsleistung:
    
    """Beschreibt eine Prüfungsleistung, die zu einem Modul gehört.

    Die Note ist zunächst leer (None) und wird erst gesetzt, sobald die
    Prüfungsleistung bewertet wurde.
    """

    typ: Pruefungstyp
    datum: str
    note: Optional[float] = None

    def ist_bewertet(self) -> bool:
        """Gibt True zurück, wenn bereits eine Note eingetragen ist."""
        return self.note is not None
    typ: Pruefungstyp
    datum: str
    note: Optional[float] = None

    def ist_bewertet(self) -> bool:
        return self.note is not None


@dataclass
class Modul:
    """Beschreibt ein Modul, zu dem genau eine Prüfungsleistung gehört."""

    name: str
    ects: int
    pruefungsleistung: Pruefungsleistung


@dataclass
class Semester:
    """Fasst die Module zusammen, die in einem Semester belegt werden."""

    nummer: int
    startdatum: str
    module: list[Modul] = field(default_factory=list)

    def modul_hinzufuegen(self, modul: Modul) -> None:
        """Fügt dem Semester ein Modul hinzu."""
        self.module.append(modul)


@dataclass
class Studiengang:
    """Stellt einen Studiengang mit Namen und Regelstudienzeit dar und verwaltet dessen Semester."""

    name: str
    regelstudienzeit: int
    semester: list[Semester] = field(default_factory=list)

    def semester_hinzufuegen(self, semester: Semester) -> None:
        """Fügt dem Studiengang ein Semester hinzu."""
        self.semester.append(semester)


if __name__ == "__main__":
    p = Pruefungsleistung(Pruefungstyp.KLAUSUR, "15.02.2026", 2.3)
    m = Modul("Statistik", 5, p)
    s = Semester(1, "01.10.2025")
    s.modul_hinzufuegen(m)
    sg = Studiengang("B. Sc. Cyber Security", 6)
    sg.semester_hinzufuegen(s)
    print(sg)