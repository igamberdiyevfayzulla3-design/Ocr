import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from PIL import Image
import pytesseract
import requests

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📷 OCR Bot tayyor! Rasm yuboring, matnni chiqaraman.")

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]
    file = await context.bot.get_file(photo.file_id)

    file_path = "image.jpg"
    await file.download_to_drive(file_path)

    image = Image.open(file_path)
    text = pytesseract.image_to_string(image)

    if text.strip():
        await update.message.reply_text(f"📄 Aniqlangan matn:\n\n{text}")
    else:
        await update.message.reply_text("❌ Matn topilmadi.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    print("Bot ishlayapti...")
    app.run_polling()

if __name__ == "__main__":
    main()
