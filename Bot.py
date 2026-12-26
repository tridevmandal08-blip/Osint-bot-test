
# Python | osint_bot.py | Python 3.10+ | Telegram VPS

import telebot
import requests
import socket
import re

# CONFIGURATION
BOT_TOKEN =9071387638:AAFNS7c62byNgiSjMV-suKGOO4EDtSOj3E0
API_KEY = "marco"
API_URL = "https://bronx-ultra-king.duckdns.org/api/custom/tg?key=Special&num="

OWNER_ID = 5776057380

bot = telebot.TeleBot(BOT_TOKEN)

# START COMMAND
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🔍 MARCO OSINT BOT\n\n"
        "Welcome to OSINT Information System.\n\n"
        "Available Commands:\n"
        "/id - Telegram ID\n"
        "/ip - IP Information\n"
        "/domain - Domain Lookup\n"
        "/username - Username Check\n"
        "/owner - Owner Information\n"
        "/help - Help Menu"
    )

# HELP COMMAND
@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(
        message,
        "🔍 OSINT BOT COMMANDS\n\n"
        "/id\n"
        "/ip 8.8.8.8\n"
        "/domain example.com\n"
        "/username marco\n"
        "/owner"
    )

# USER ID
@bot.message_handler(commands=['id'])
def get_id(message):
    user = message.from_user

    bot.reply_to(
        message,
        f"🆔 USER INFORMATION\n\n"
        f"User ID: {user.id}\n"
        f"Username: @{user.username or 'Not Set'}"
    )

# OWNER COMMAND
@bot.message_handler(commands=['owner'])
def owner(message):
    bot.reply_to(
        message,
        f"👑 BOT OWNER\n\n"
        f"Owner ID: {OWNER_ID}"
    )

# IP LOOKUP
@bot.message_handler(commands=['ip'])
def ip_lookup(message):
    args = message.text.split()

    if len(args) != 2:
        return bot.reply_to(message, "Usage: /ip 8.8.8.8")

    try:
        data = requests.get(
            f"https://ipwho.is/{args[1]}",
            timeout=10
        ).json()

        if not data.get("success"):
            return bot.reply_to(message, "Invalid IP.")

        bot.reply_to(
            message,
            f"🔍 IP INFORMATION\n\n"
            f"IP: {data.get('ip')}\n"
            f"Country: {data.get('country')}\n"
            f"City: {data.get('city')}\n"
            f"Region: {data.get('region')}\n"
            f"ISP: {data.get('connection', {}).get('isp')}"
        )

    except requests.RequestException:
        bot.reply_to(message, "IP API unavailable.")

# DOMAIN LOOKUP
@bot.message_handler(commands=['domain'])
def domain_lookup(message):
    args = message.text.split()

    if len(args) != 2:
        return bot.reply_to(message, "Usage: /domain example.com")

    domain = args[1].lower()

    if not re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,}", domain):
        return bot.reply_to(message, "Invalid domain.")

    try:
        ip = socket.gethostbyname(domain)

        bot.reply_to(
            message,
            f"🌐 DOMAIN INFORMATION\n\n"
            f"Domain: {domain}\n"
            f"IP Address: {ip}"
        )

    except socket.gaierror:
        bot.reply_to(message, "Domain lookup failed.")

# USERNAME CHECK
@bot.message_handler(commands=['username'])
def username_check(message):
    args = message.text.split()

    if len(args) != 2:
        return bot.reply_to(message, "Usage: /username marco")

    username = args[1].lstrip("@")

    if not re.fullmatch(r"[A-Za-z0-9_]{3,32}", username):
        return bot.reply_to(message, "Invalid username.")

    bot.reply_to(
        message,
        f"🔎 USERNAME CHECK\n\n"
        f"Username: @{username}\n"
        f"Format: Valid"
    )

# API PLACEHOLDER
def api_lookup(user_id):
    # Add your authorized API integration here later.
    return {"status": "API_NOT_CONFIGURED"}

print("MARCO OSINT BOT STARTED")

bot.infinity_polling(skip_pending=True)
