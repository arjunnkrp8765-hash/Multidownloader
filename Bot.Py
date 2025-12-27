import telebot
from yt_dlp import YoutubeDL

API_TOKEN = 'APNA_BOT_TOKEN_YAHAN_DALO'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text
    bot.reply_to(message, "⚡ Processing... please wait!")
    
    try:
        ydl_opts = {
            'format': 'best',
            'outtmpl': 'video.mp4',
            'max_filesize': 50 * 1024 * 1024  # 50MB limit for Telegram
        }
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        with open('video.mp4', 'rb') as video:
            bot.send_video(message.chat.id, video)
    except Exception as e:
        bot.reply_to(message, f"❌ Error: {str(e)}")

bot.polling()
