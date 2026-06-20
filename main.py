import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

movies = {
    "1001": "https://t.me/your_channel/1",
    "1002": "https://t.me/your_channel/2",
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎬 Kino botga xush kelibsiz!\nKod yuboring (masalan: 1001)"
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text in movies:
        await update.message.reply_text(f"🎬 Kino: {movies[text]}")
    else:
        await update.message.reply_text("❌ Kino topilmadi!")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, handle))

    app.run_polling()

if __name__ == "__main__":
    main()
