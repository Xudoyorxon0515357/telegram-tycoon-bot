import tkinter as tk
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API = os.getenv("API_URL") or "http://127.0.0.1:8000"
USER_ID = "pc_player"

# регистрируем пользователя
requests.post(f"{API}/register", json={"user_id": USER_ID, "username": "pc"})

def click():
    requests.post(f"{API}/click/{USER_ID}")
    update_balance()

def bonus():
    requests.post(f"{API}/bonus/{USER_ID}")
    update_balance()

def update_balance():
    r = requests.get(f"{API}/balance/{USER_ID}").json()
    balance_var.set(f"Баланс: {r['balance']}")

root = tk.Tk()
root.title("Tycoon PC")

balance_var = tk.StringVar()
tk.Label(root, textvariable=balance_var, font=("Arial", 18)).pack(pady=10)

tk.Button(root, text="Клик 💥", font=("Arial", 16), command=click).pack(pady=5)
tk.Button(root, text="Бонус 🎁", font=("Arial", 14), command=bonus).pack(pady=5)

update_balance()
root.mainloop()
