from modelle import Studiengang

ZIEL_NOTE = 2.5


class Dashboard:
    """Gibt den aktuellen Stand der Studienziele auf der Kommandozeile aus."""

    def zeige_uebersicht(self, studiengang: Studiengang) -> None:
        """Zeigt Fortschritt und Notendurchschnitt und vergleicht sie mit den Zielen."""
        fortschritt = studiengang.berechne_fortschritt()
        durchschnitt = studiengang.berechne_notendurchschnitt()

        print("=" * 45)
        print(f"Dashboard: {studiengang.name}")
        print("=" * 45)

        print("Ziel 1: Studium in 1 Jahr abschließen")
        print(f"  Fortschritt: {fortschritt:.1f} % der ECTS bestanden")

        print(f"Ziel 2: Notendurchschnitt {ZIEL_NOTE} oder besser")
        if durchschnitt is None:
            print("  Noch keine Note eingetragen")
        else:
            if durchschnitt <= ZIEL_NOTE:
                status = "erreicht"
            else:
                status = "nicht erreicht"
            print(f"  Aktueller Durchschnitt: {durchschnitt:.2f} ({status})")