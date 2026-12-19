class TicTacToeLogik:
    def __init__(self):
        self.spielfeld = [["" for _ in range(3)] for _ in range(3)]
        self.aktueller_spieler = "X"
        self.spiel_vorbei = False

    def zug_machen(self, zeile: int, spalte: int) -> bool:
        """Setzt das Zeichen, wenn das Feld frei ist und das Spiel noch läuft."""
        if self.spiel_vorbei or self.spielfeld[zeile][spalte] != "":
            return False

        self.spielfeld[zeile][spalte] = self.aktueller_spieler
        return True

    def spieler_wechseln(self):
        if self.aktueller_spieler == "X":
            self.aktueller_spieler = "O"
        else:
            self.aktueller_spieler = "X"

    def gewinner_pruefen(self) -> str | None:
        s = self.spielfeld
        # Zeilen und Spalten prüfen
        for i in range(3):
            if s[i][0] == s[i][1] == s[i][2] != "":
                self.spiel_vorbei = True
                return s[i][0]
            if s[0][i] == s[1][i] == s[2][i] != "":
                self.spiel_vorbei = True
                return s[0][i]

        # Diagonalen prüfen
        if s[0][0] == s[1][1] == s[2][2] != "":
            self.spiel_vorbei = True
            return s[0][0]
        if s[0][2] == s[1][1] == s[2][0] != "":
            self.spiel_vorbei = True
            return s[0][2]

        return None

    def ist_unentschieden(self) -> bool:
        for zeile in self.spielfeld:
            if "" in zeile:
                return False
        self.spiel_vorbei = True
        return True

    def neustart(self):
        self.spielfeld = [["" for _ in range(3)] for _ in range(3)]
        self.aktueller_spieler = "X"
        self.spiel_vorbei = False