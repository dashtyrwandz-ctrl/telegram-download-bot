
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

import yt_dlp
import os



TOKEN = "8067780881:AAEaMCLWtNS-Dpqrob8q-uB8nFbPc8--znQ"



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    This function runs when the user sends /start
    """
    await update.message.reply_text(
        "👋 Welcome!\n"
        "Send me a YouTube link and I will download the video for you.\n"
        "⚠️ Very large videos may not work."
    )



async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    This function runs when the user sends ANY normal text
    (we assume the text is a YouTube link)
    """

    url = update.message.text         
    chat_id = update.message.chat_id   

    await update.message.reply_text("⏳ Downloading... please wait")

    
    ydl_opts = {
    "format": "bv*[filesize<45M]+ba/b[filesize<45M]/best",
    "outtmpl": "video.%(ext)s",
    "merge_output_format": "mp4",
    "quiet": True,

}


    try:
       
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        file_path = "video.mp4"

      
        file_size = os.path.getsize(file_path)

        
        if file_size <= MAX_FILE_SIZE:
            with open(file_path, "rb") as video_file:
                await context.bot.send_video(
                    chat_id=chat_id,
                    video=video_file
                )
        else:
            await update.message.reply_text(
                "⚠️ Video is too large for Telegram.\n"
                "Try a shorter video or audio-only."
            )

       
        os.remove(file_path)

    except Exception as error:
        
        await update.message.reply_text(
            f"❌ Download failed:\n{error}"
        )




def main():
    """
    This function creates the bot and starts it
    """

    app = ApplicationBuilder().token(TOKEN).build()

 
    app.add_handler(CommandHandler("start", start))

 
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, download_video)
    )

    print("🤖 Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
