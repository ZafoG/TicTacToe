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
        pass

    def neustart(self):
        pass

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()