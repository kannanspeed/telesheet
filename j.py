import datetime, gspread, logging
from google.oauth2.service_account import Credentials
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# ------------- CONFIG -------------
GOOGLE_SHEET_ID   = "1tC1h7jrz27WZmxnROMZJ59DnYRcAFcWLOUcOsRRFcSI"   # <- your sheet id (long string in the URL)
TELEGRAM_BOT_TOKEN = "8218886460:AAG7HBGNRsZ7MCLvo5JaO1RXHEVXPJeJqY4"         # <- from @BotFather
# ------------- END CONFIG ---------

# Google Sheets connection
scope = ["https://www.googleapis.com/auth/spreadsheets"]
gc = gspread.authorize(Credentials.from_service_account_file("credentials.json", scopes=scope))
sheet = gc.open_by_key(GOOGLE_SHEET_ID).worksheet("Messages")

# Telegram handler
async def handle_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    now  = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sheet.append_row([now, text])        # <-- save row
    await update.message.reply_text("Saved ✔")

# Run bot
app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_msg))
logging.basicConfig(level=logging.INFO)
print("Bot is running…")
app.run_polling()