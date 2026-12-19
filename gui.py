import tkinter as tk
from tkinter import messagebox

# 1. Hauptfenster erstellen
root = tk.Tk()
root.title("Tic Tac Toe")

# 2. Funktion, die beim Klick auf ienen Button aufgerufen wird
def feld_geklickt(zeile, spalte):
    print(f"Klick auf Zeile {zeile}, Spalte {spalte}")

# 3. 3x3-Gitter aus Buttons erstellen
buttons = []
for zeile in range(3):
    reihe = []
    for spalte in range(3):
        btn = tk.Button(
            root,
            text="",
            font=("Arial", 24),
            width=5,
            height=2,
            command=lambda z=zeile, s=spalte : feld_geklickt(z,s)
        )
        btn.grid(row=zeile, column=spalte)
        reihe.append(btn)
buttons.append(reihe)

# 4. Fenster offen halten
root.mainloop()