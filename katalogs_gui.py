# Filmu un spēļu katalogs v0.5 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox
import random

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    izveletais_tips = filtra_tips.get()
    mekletais_teksts = ievade_meklesana.get().strip().lower()
    atrasti = 0

    for ieraksts in katalogs:
        if izveletais_tips == "Tikai filmas" and ieraksts["tips"] != "Filma":
            continue
        if izveletais_tips == "Tikai spēles" and ieraksts["tips"] != "Spēle":
            continue

        if mekletais_teksts != "":
            if not (mekletais_teksts in ieraksts["nosaukums"].lower() or mekletais_teksts in ieraksts["zanrs"].lower()):
                continue

        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)
        atrasti += 1

    if atrasti == 0:
        saraksta_logs.insert(tk.END, "Nekas netika atrasts")

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = ievade_tips.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = ievade_statuss.get()

    # 1. Tukšu teksta lauku pārbaude
    if n == "" or z == "" or v_teksts == "":
        messagebox.showerror("Kļūda", "Nosaukums, žanrs un vērtējums nedrīkst būt tukši!")
        return

    # 2. Vērtējuma tipa un robežu pārbaude
    try:
        v = int(v_teksts)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim (0–10)!")
        return

    if not (0 <= v <= 10):
        messagebox.showerror("Kļūda", "Vērtējumam jābūt robežās no 0 līdz 10!")
        return

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_tips.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.set("Pabeigts")
    atjaunot_sarakstu()

def ieteikt_ierakstu():
    planotie = []
    for ieraksts in katalogs:
        if ieraksts["statuss"] == "Plānots":
            planotie.append(ieraksts)

    if len(planotie) == 0:
        messagebox.showinfo("Ieteikums", "Katalogā nav neviena plānota ieraksta!")
        return

    izveletais = random.choice(planotie)
    messagebox.showinfo(
        "Ko skatīties / spēlēt šovakar?",
        f"Iesaku: {izveletais['nosaukums']} ({izveletais['tips']}, {izveletais['zanrs']})"
    )

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.5")
logs.geometry("450x670")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.pack(pady=5)

# Meklēšana un filtrēšana
tk.Label(logs, text="Filtrēt pēc tipa:").pack()
filtra_tips = tk.StringVar(value="Visi")
tk.OptionMenu(logs, filtra_tips, "Visi", "Tikai filmas", "Tikai spēles").pack()

tk.Label(logs, text="Meklēt pēc nosaukuma vai žanra:").pack()
ievade_meklesana = tk.Entry(logs)
ievade_meklesana.pack()

tk.Button(logs, text="Meklēt / Filtrēt", command=atjaunot_sarakstu).pack(pady=5)

tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.pack()

# 3. Atļautās vērtības (OptionMenu B variantam)
tk.Label(logs, text="Tips (Filma/Spēle):").pack()
ievade_tips = tk.StringVar(value="Filma")
tk.OptionMenu(logs, ievade_tips, "Filma", "Spēle").pack()

tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.pack()

tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.pack()

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.StringVar(value="Pabeigts")
tk.OptionMenu(logs, ievade_statuss, "Pabeigts", "Plānots").pack()

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)
tk.Button(logs, text="Ko skatīties / spēlēt šovakar?", command=ieteikt_ierakstu).pack(pady=5)

atjaunot_sarakstu()
logs.mainloop()
