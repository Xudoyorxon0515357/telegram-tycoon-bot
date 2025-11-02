import telebot, requests

BOT_TOKEN = "8598046233:AAH4gTSojbUH_rfA-A_PMAd4f-vNr-GtPEs"
API_URL = "http://127.0.0.1:8000"

bot = telebot.TeleBot(BOT_TOKEN)


def post(path, user_id):
    return requests.post(f"{API_URL}{path}", json={"user_id": user_id}).json()


@bot.message_handler(commands=["start"])
def start(message):
    post("/start", message.from_user.id)
    bot.send_message(message.chat.id, "✅ Ты начал игру! Нажимай /balance /work /click /bonus")


@bot.message_handler(commands=["balance"])
def balance(message):
    r = post("/balance", message.from_user.id)
    bot.send_message(message.chat.id, f"💰 Баланс: {r['balance']}")


@bot.message_handler(commands=["work"])
def work(message):
    r = post("/work", message.from_user.id)
    bot.send_message(message.chat.id, f"🪙 +1 | Баланс: {r['balance']}")


@bot.message_handler(commands=["click"])
def click(message):
    r = post("/click", message.from_user.id)
    if r["bonus"]:
        bot.send_message(message.chat.id, f"🎁 Бонус +5!\n💰 Баланс: {r['balance']}")
    else:
        bot.send_message(message.chat.id, f"👆 Клик!\n💰 Баланс: {r['balance']}")


@bot.message_handler(commands=["bonus"])
def bonus(message):
    r = post("/bonus", message.from_user.id)
    bot.send_message(message.chat.id, f"🎁 +5! Баланс: {r['balance']}")


bot.polling(none_stop=True)
