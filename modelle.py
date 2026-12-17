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

    def berechne_notendurchschnitt(self) -> Optional[float]:
        """Berechnet den ECTS-gewichteten Durchschnitt aller bewerteten Prüfungen."""
        summe = 0.0
        ects_summe = 0
        for semester in self.semester:
            for modul in semester.module:
                if modul.pruefungsleistung.ist_bewertet():
                    summe += modul.pruefungsleistung.note * modul.ects
                    ects_summe += modul.ects
        if ects_summe == 0:
            return None
        return summe / ects_summe

    def berechne_fortschritt(self) -> float:
        """Berechnet in Prozent, wie viele der ECTS-Punkte bereits bestanden sind."""
        gesamt_ects = 0
        erreichte_ects = 0
        for semester in self.semester:
            for modul in semester.module:
                gesamt_ects += modul.ects
                pruefung = modul.pruefungsleistung
                if pruefung.ist_bewertet() and pruefung.note <= 4.0:
                    erreichte_ects += modul.ects
        if gesamt_ects == 0:
            return 0.0
        return erreichte_ects / gesamt_ects * 100


if __name__ == "__main__":
    p = Pruefungsleistung(Pruefungstyp.KLAUSUR, "15.02.2026", 2.3)
    m = Modul("Statistik", 5, p)
    s = Semester(1, "01.10.2025")
    s.modul_hinzufuegen(m)
    sg = Studiengang("B. Sc. Cyber Security", 6)
    sg.semester_hinzufuegen(s)
    print(sg.berechne_notendurchschnitt())
    print(sg.berechne_fortschritt())
    print(sg)