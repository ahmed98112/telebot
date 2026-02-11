import telebot
import subprocess
import os
import uuid

import os
TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 أهلاً بيك\n"
        "📎 دز رابط TikTok أو Instagram (Reels / Post) للتحميل"
    )

def download_video(url, output_name):
    subprocess.run(
        [
            "yt-dlp",
            "-f", "mp4",
            "-o", output_name,
            url
        ],
        check=True
    )

@bot.message_handler(func=lambda m: m.text and (
    "tiktok.com" in m.text or
    "instagram.com" in m.text or
    "instagr.am" in m.text
))
def handle_download(message):
    bot.reply_to(message, "⏳ جاري التحميل...")

    file_id = str(uuid.uuid4())
    filename = f"{file_id}.mp4"

    try:
        download_video(message.text, filename)

        with open(filename, "rb") as video:
            bot.send_video(message.chat.id, video)

        os.remove(filename)

    except Exception as e:
        bot.reply_to(message, "❌ صار خطأ أثناء التحميل (تأكد الرابط عام)")
        print(e)

@bot.message_handler(func=lambda m: True)
def fallback(message):
    bot.reply_to(message, "❌ دز رابط TikTok أو Instagram صحيح")

bot.polling()
