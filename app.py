from flask import Flask, request
import requests

# Your Telegram Bot details
BOT_TOKEN = "8106137048:AAGlBY5dnZquwG2kknZ_51qeW2tBQyJhEtM"
CHAT_ID = "-1002800234807"

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

@app.route("/conversion", methods=["GET", "POST"])
def conversion():
    # Get values from DreamAffiliate postback
    amount = request.args.get("amount", "0")
    trxid = request.args.get("transaction_id", "N/A")

    # Format the Telegram message
    message = f"💰 New Conversion!\nAmount: {amount}\nTransaction ID: {trxid}"

    # Send message to Telegram
    requests.get(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        params={"chat_id": CHAT_ID, "text": message}
    )

    return "OK"  # Response to DreamAffiliate

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
