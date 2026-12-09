# Filmu un spēļu katalogs v0.6 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox, simpledialog
import random

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

redzamie_ieraksti = []

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    redzamie_ieraksti.clear()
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
        redzamie_ieraksti.append(ieraksts)
        atrasti += 1

    if atrasti == 0:
        saraksta_logs.insert(tk.END, "Nekas netika atrasts")

def dzest_ierakstu():
    izvele = saraksta_logs.curselection()
    if not izvele or len(redzamie_ieraksti) == 0:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā iezīmē ierakstu!")
        return

    izveletais = redzamie_ieraksti[izvele[0]]
    katalogs.remove(izveletais)
    atjaunot_sarakstu()

def mainit_statusu():
    izvele = saraksta_logs.curselection()
    if not izvele or len(redzamie_ieraksti) == 0:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā iezīmē ierakstu!")
        return

    izveletais = redzamie_ieraksti[izvele[0]]

    if izveletais["statuss"] == "Pabeigts":
        messagebox.showinfo("Informācija", "Šis ieraksts jau ir atzīmēts kā pabeigts!")
        return

    v_teksts = simpledialog.askstring("Vērtējums", "Ievadi vērtējumu (1–10):")
    if v_teksts is None:
        return

    try:
        v = int(v_teksts.strip())
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim (1–10)!")
        return

    if not (1 <= v <= 10):
        messagebox.showerror("Kļūda", "Vērtējumam jābūt robežās no 1 līdz 10!")
        return

    izveletais["statuss"] = "Pabeigts"
    izveletais["vertejums"] = v
    atjaunot_sarakstu()

def mainit_vertejuma_lauku(izvele):
    if izvele == "Plānots":
        ievade_vertejums.delete(0, tk.END)
        ievade_vertejums.config(state="disabled")
    else:
        ievade_vertejums.config(state="normal")

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = ievade_tips.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = ievade_statuss.get()

    # 1. Tukšu teksta lauku pārbaude
    if n == "" or z == "" or (s == "Pabeigts" and v_teksts == ""):
        messagebox.showerror("Kļūda", "Nosaukums, žanrs un vērtējums nedrīkst būt tukši!")
        return

    # 2. Vērtējuma tipa un robežu pārbaude
    if s == "Plānots":
        if v_teksts != "" and v_teksts != "0":
            messagebox.showerror("Kļūda", "Plānotam ierakstam nevar pievienot vērtējumu!")
            return
        v = 0
    else:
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
    ievade_vertejums.config(state="normal")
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
logs.title("Filmu un spēļu katalogs v0.6")
logs.geometry("450x740")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.pack(pady=5)

tk.Button(logs, text="Dzēst izvēlēto", command=dzest_ierakstu).pack(pady=2)
tk.Button(logs, text="Atzīmēt kā pabeigtu", command=mainit_statusu).pack(pady=2)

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
tk.OptionMenu(logs, ievade_statuss, "Pabeigts", "Plānots", command=mainit_vertejuma_lauku).pack()

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)
tk.Button(logs, text="Ko skatīties / spēlēt šovakar?", command=ieteikt_ierakstu).pack(pady=5)

atjaunot_sarakstu()
logs.mainloop()
