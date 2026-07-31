import re
from profile import save_name

from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from config import BOT_TOKEN
from gemini import ask_ai
from memory import add_message, clear_memory


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 Welcome to RynovaX AI!\n\nMujhse kuch bhi puchho."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 Commands:\n"
        "/start - Start Bot\n"
        "/help - Help\n"
        "/clear - Clear Memory"
    )


async def clear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    clear_memory(update.effective_user.id)
    await update.message.reply_text("✅ Memory cleared.")


async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_message = update.message.text

    match = re.search(r"(mera naam|my name is)\s+(.+)", user_message, re.IGNORECASE)

    if match:
        name = match.group(2).strip()
        save_name(user_id, name)

    try:
        add_message(user_id, "User", user_message)

        await context.bot.send_chat_action(
            chat_id=update.effective_chat.id,
            action=ChatAction.TYPING
        )

        reply = ask_ai(user_id, user_message)

        add_message(user_id, "Assistant", reply)

        await update.message.reply_text(reply)

    except Exception as e:
        print("Chat Error:", e)
        await update.message.reply_text(f"❌ Error: {e}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("clear", clear))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    print("🚀 RynovaX AI V1.1 Started!")

    app.run_polling()


if __name__ == "__main__":
    main()
