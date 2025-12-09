import telebot
from telebot import types
from telegram.error import TelegramError
import re
import logging

Token = "bot-token"
TG_owner_ID = "you_telegramm-id"
bot = telebot.TeleBot(Token)

def share(chat_id, message_id):
    try:
        forwarded_msg = bot.get_message(chat_id, message_id)

        if forwarded_msg.content_type == 'text':
            for i in read_user_ids() :
                try:
                    bot.send_message(i, forwarded_msg.text)
                except telebot.apihelper.ApiTelegramException:
                    print("blocked" + str(i))
                finally:
                    print("error")  

        elif forwarded_msg.content_type == 'photo':
            caption = forwarded_msg.caption if forwarded_msg.caption else ''
            for i in read_user_ids() :
                try:
                    bot.send_photo(i, forwarded_msg.photo[-1].file_id, caption=caption)
                except telebot.apihelper.ApiTelegramException:
                    print("blocked" + str(i))
                finally:
                    print("error")  
           

        elif forwarded_msg.content_type == 'video':
            caption = forwarded_msg.caption if forwarded_msg.caption else ''
            for i in read_user_ids() :
                try:
                    bot.send_video(i, forwarded_msg.video.file_id, caption=caption)
                except telebot.apihelper.ApiTelegramException:
                    print("blocked" + str(i))
                finally:
                    print("error")  
            

        elif forwarded_msg.content_type == 'document':
            caption = forwarded_msg.caption if forwarded_msg.caption else ''
            for i in read_user_ids() :
                try:
                    bot.send_document(i, forwarded_msg.document.file_id, caption=caption)
                except telebot.apihelper.ApiTelegramException:
                    print("blocked" + str(i))
                finally:
                    print("error")  

        elif forwarded_msg.content_type == 'audio':
            caption = forwarded_msg.caption if forwarded_msg.caption else ''
            for i in read_user_ids() :
                try:
                    bot.send_audio(i, forwarded_msg.audio.file_id, caption=caption)
                except telebot.apihelper.ApiTelegramException:
                    print("blocked" + str(i))
                finally:
                    print("error")  

        elif forwarded_msg.content_type == 'voice':
            caption = forwarded_msg.caption if forwarded_msg.caption else ''
            for i in read_user_ids() :
                try:
                    bot.send_voice(i, forwarded_msg.voice.file_id, caption=caption)
                except telebot.apihelper.ApiTelegramException:
                    print("blocked" + str(i))
                finally:
                    print("error")  


        elif forwarded_msg.content_type == 'animation':  # GIF
            caption = forwarded_msg.caption if forwarded_msg.caption else ''
            for i in read_user_ids() :
                try:
                    bot.send_animation(i, forwarded_msg.animation.file_id, caption=caption)
                except telebot.apihelper.ApiTelegramException:
                    print("blocked" + str(i))
                finally:
                    print("error")  
            

    except Exception as e:
        logging.error(f"Ошибка при получении сообщения: {e}")
        bot.send_message(message.chat.id, "Не удалось получить сообщение. Проверьте ссылку и доступность чата.")  

def read_user_ids():
    try:
        with open('users.txt', 'r') as file:
            return [int(line.strip()) for line in file]
    except FileNotFoundError:
        with open('users.txt', 'w'):
            pass
        return []

def write_user_id(user_id):
    with open('users.txt', 'a+') as file:
        if user_id not in read_user_ids():
            file.write(f'{user_id}\n')

def extract_message_info(url):
    try:
        pattern = r't\.me/(?:c/)?(\S+)/(\d+)'
        match = re.search(pattern, url)
        if not match:
            return None, None

        chat_part, message_id = match.groups()
        message_id = int(message_id)

        if chat_part.isdigit() or chat_part.startswith('-'):
            chat_id = chat_part
        else:
            chat_id = f"@{chat_part}"

        return chat_id, message_id
    finally:
        print("err")


@bot.message_handler(func=lambda message: True)
def handle_any_message(message):
    try:
        usersid.append(message.from_user.id)
    finally:
        print("error")  

@bot.message_handler(commands=['/ShareM'])
def handle_infomessage(message):
    try:
        if TG_owner_ID == message.from_user.id :
            args = message.text.split()
            if len(args) != 2:
                bot.reply_to(message, "Пожалуйста, укажите ссылку после команды /infomessage.")
                return

            url = args[1]

            chat_id, message_id = extract_message_info(url)
            if not chat_id or not message_id:
                bot.reply_to(message, "Некорректная ссылка. Пример: https://t.me/username/123")
                return
        
            share(chat_id, message_id)
    finally:
        print("error")  
