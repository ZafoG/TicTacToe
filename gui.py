import tkinter as tk
from tkinter import messagebox

# 1. Hauptfenster erstellen
root = tk.Tk()
root.title("Tic Tac Toe")

# 2. Funktion, die beim Klick auf ienen Button aufgerufen wird
def feld_geklickt(zeile, spalte):
    print(f"Klick auf Zeile {zeile}, Spalte {spalte}")


# 4. Fenster offen halten
root.mainloop()