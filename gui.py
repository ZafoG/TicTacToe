import tkinter as tk
from tkinter import messagebox
from logic import TicTacToeLogik

class TicTacToeGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Tic Tac Toe")

        # Die Spiellogik als eigenes Objekt einbinden
        self.logik = TicTacToeLogik()

        # 3x3-Gitter aus buttons erstellen
        self.buttons: list[list[tk.Button]] = []
        for zeile in range(3):
            reihe = []
            for spalte in range(3):
                reihe = []
                for spalte in range(3):
                    btn = tk.Button(
                        self.root,
                        text="",
                        font=("Arial", 24),
                        width=5,
                        height=2,
                        command=lambda z=zeile, s=spalte: self.feld_geklickt(z,s,)
                    )
                    btn.grid(row=zeile, column=spalte)
                    reihe.append(btn)
                self.buttons.append(reihe)

    def feld_geklickt(self, zeile: int, spalte: int):
        # 1. Logik fragen, ob der Zug gültig ist
        if not self.logik.zug_machen(zeile, spalte):
            return

        # 2. Button-Text in der GUI aktualisieren
        self.buttons[zeile][spalte].config(text=self.logik.aktueller_spieler)

        # 3. Prüfen, ob jemand gewonnen hat oder es unentschieden ist
        gewinner = self.logik.gewinner_pruefen()
        if gewinner is not None:
            messagebox.showinfo("Spiel vorbei", f"Spieler {gewinner} hat gewonnen!")
            self.neustart()
            return
        if self.logik.ist_unentschieden():
            messagebox.showinfo("Spiel vorbei", "Unentschieden!")
            self.neustart()
            return

        # 4. Nächster Spieler ist dran
        self.logik.spieler_wechseln()

    def neustart(self):
        self.logik.neustart()
        for zeile in range(3):
            for spalte in range(3):
                self.buttons[zeile][spalte].config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()