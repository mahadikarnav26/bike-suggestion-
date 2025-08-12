import tkinter as tk
from tkinter import ttk

bikes = {
    "Low (< ₹1L)": {
        "Daily commute": ["Hero Splendor Plus", "Bajaj Platina", "TVS Sport"],
        "Touring": ["Bajaj Avenger Street 160", "Suzuki Intruder", "Hero Xpulse 200"],
        "Racing": ["Yamaha R15 V3", "Suzuki Gixxer SF", "KTM RC 125"],
        "Off-road": ["Hero Xpulse 200", "Royal Enfield Himalayan", "Honda CB500X"]
    },
    "Mid (₹1L - ₹3L)": {
        "Daily commute": ["Honda Unicorn", "Bajaj Pulsar 220F", "TVS Apache RTR 200"],
        "Touring": ["Royal Enfield Meteor 350", "Bajaj Dominar 250", "Honda CB350RS"],
        "Racing": ["KTM RC 390", "Yamaha R3", "Kawasaki Ninja 300"],
        "Off-road": ["Royal Enfield Himalayan", "KTM Adventure 250", "BMW G 310 GS"]
    },
    "High (> ₹3L)": {
        "Daily commute": ["Triumph Speed 400", "Honda CB650R", "Kawasaki Z650"],
        "Touring": ["Kawasaki Versys 650", "Harley Davidson X440", "Triumph Tiger 660"],
        "Racing": ["Ducati Panigale V4", "BMW S1000RR", "Yamaha R1"],
        "Off-road": ["Triumph Tiger 900", "Honda Africa Twin", "KTM 1290 Super Adventure"]
    }
}

def suggest_bike():
    budget = budget_var.get()
    purpose = purpose_var.get()
    if budget in bikes and purpose in bikes[budget]:
        result.set("\n".join(bikes[budget][purpose]))
    else:
        result.set("No suggestions found.")

root = tk.Tk()
root.title("Bike Suggestion App")
root.geometry("300x300")

budget_var = tk.StringVar()
purpose_var = tk.StringVar()
result = tk.StringVar()

ttk.Label(root, text="Select Budget:").pack(pady=5)
ttk.Combobox(root, textvariable=budget_var, values=list(bikes.keys())).pack()

ttk.Label(root, text="Select Purpose:").pack(pady=5)
ttk.Combobox(root, textvariable=purpose_var, values=["Daily commute", "Touring", "Racing", "Off-road"]).pack()

ttk.Button(root, text="Suggest", command=suggest_bike).pack(pady=10)

ttk.Label(root, textvariable=result, justify="center").pack(pady=10)

root.mainloop()