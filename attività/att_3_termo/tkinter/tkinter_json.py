import json
import os
import tkinter as tk
from tkinter import ttk

FILE_DATI = "dati.json"
MAX_RIGHE = 500           # mostra solo le letture più recenti
ultima_modifica = None


def aggiorna():
    global ultima_modifica
    try:
        modifica = os.path.getmtime(FILE_DATI)
        if modifica != ultima_modifica:
            with open(FILE_DATI, "r", encoding="utf-8") as f:
                letture = json.load(f)
            mostra(letture)
            ultima_modifica = modifica
    except FileNotFoundError:
        stato.config(text="In attesa del file " + FILE_DATI)
    except (OSError, json.JSONDecodeError):
        stato.config(text="File non leggibile, riprovo...")
    finestra.after(2000, aggiorna)  # ricontrolla tra 2 secondi


def mostra(letture):
    tabella.delete(*tabella.get_children())
    for d in reversed(letture[-MAX_RIGHE:]):  # le più recenti in alto
        tabella.insert("", "end", values=(
            d.get("data_ora", ""), d.get("celsius", ""),
            d.get("fahrenheit", ""), d.get("kelvin", "")))
    if letture:
        valore.config(text="{} °C".format(letture[-1].get("celsius", "--")))
    stato.config(text="Letture totali: {}".format(len(letture)))


finestra = tk.Tk()
finestra.title("Temperature ESP32")
finestra.geometry("600x420")

valore = tk.Label(finestra, text="-- °C", font=("Arial", 36, "bold"))
valore.pack(pady=10)

stato = tk.Label(finestra, text="")
stato.pack(side="bottom", pady=5)

colonne = ("Data e ora", "Celsius", "Fahrenheit", "Kelvin")
tabella = ttk.Treeview(finestra, columns=colonne, show="headings")
for nome, larghezza in zip(colonne, (200, 100, 100, 100)):
    tabella.heading(nome, text=nome)
    tabella.column(nome, width=larghezza, anchor="center")

barra = ttk.Scrollbar(finestra, orient="vertical", command=tabella.yview)
tabella.configure(yscrollcommand=barra.set)
barra.pack(side="right", fill="y")
tabella.pack(fill="both", expand=True, padx=(10, 0))

aggiorna()
finestra.mainloop()