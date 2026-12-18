from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to TFM GOLD TRADER!\n\n"
        "🟢 /status - Bot status\n"
        "📊 /balance - Account balance\n"
        "🔴 /stop - Stop trading"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("TFM GOLD TRADER is online.")

async def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))

    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
