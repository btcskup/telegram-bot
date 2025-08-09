from telegram import Update
from telegram.ext import Updater, MessageHandler, Filters, CallbackContext

TOKEN = "8411377844:AAGgQm-3MzNt6u48o8z3Rnbrck57AmqVSo0"
CHANNEL_USERNAME = "nft_shoping1"

TEXT_TO_ADD = (
    "\n\n\n\n"  # Два пустых абзаца (каждый абзац = два переноса строки)
    "[ Чат по ордерам](https://t.me/batya_crypto1) / "
    "[Чат ручений](https://t.me/guarantee_batya) / "
    "[Чат по NFT](https://t.me/chatnft0)\n\n"
    "Оформляй подписки везде что бы не упустить свой окуп!"
)

def on_channel_post(update: Update, context: CallbackContext):
    message = update.channel_post
    if message and message.chat.username == CHANNEL_USERNAME:
        try:
            original_text = message.text or ""
            new_text = original_text + TEXT_TO_ADD

            context.bot.edit_message_text(
                chat_id=message.chat_id,
                message_id=message.message_id,
                text=new_text,
                parse_mode='Markdown',
                disable_web_page_preview=True  # Отключаем предпросмотр ссылок
            )
            print(f"Сообщение {message.message_id} отредактировано.")
        except Exception as e:
            print(f"Ошибка при редактировании: {e}")

def main():
    print("Запуск бота...")
    updater = Updater(token=TOKEN)
    dp = updater.dispatcher

    dp.add_handler(MessageHandler(Filters.update.channel_post, on_channel_post))

    updater.start_polling()
    print("Бот запущен и отслеживает новые сообщения в канале...")
    updater.idle()

if __name__ == "__main__":
    main()
