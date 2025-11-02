from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_user(user_id):
    res = supabase.table("users").select("*").eq("id", str(user_id)).execute()
    if res.data:
        return res.data[0]
    return None

def create_user(user_id, username="player"):
    user = get_user(user_id)
    if user:
        return user
    supabase.table("users").insert({
        "id": str(user_id),
        "username": username,
        "balance": 0,
        "clicks": 0
    }).execute()
    return get_user(user_id)

def get_balance(user_id):
    user = get_user(user_id)
    return user["balance"] if user else 0

def update_balance(user_id, amount):
    user = get_user(user_id)
    if not user:
        create_user(user_id)
        user = get_user(user_id)

    new_balance = user["balance"] + amount

    supabase.table("users").update({
        "balance": new_balance
    }).eq("id", str(user_id)).execute()

    return new_balance

def get_clicks(user_id):
    user = get_user(user_id)
    return user["clicks"] if user else 0

def add_click(user_id):
    user = get_user(user_id)
    if not user:
        create_user(user_id)
        user = get_user(user_id)

    clicks = user["clicks"] + 1
    bonus = False

    if clicks >= 10:
        clicks = 0
        update_balance(user_id, 5)
        bonus = True

    supabase.table("users").update({"clicks": clicks}).eq("id", str(user_id)).execute()

    return clicks, bonus
