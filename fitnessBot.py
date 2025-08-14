import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import requests
import json

bot = telebot.TeleBot("7749107563:AAEOtySUGwzvW0gwPUuVly1BRNMnSfoEWw0")
fitnessAi = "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"

@bot.message_handler(commands=["start"])
def strt(message):
    with open("fitness.json", "r") as file:
        bd = json.load(file)
    bot.send_message(message.chat.id, "Привет! Напиши через пробел ответы на эти вопросы: 1. Какой у тебя пол?, 2. Какой у тебя вес?, 3. Ты будешь тренироваться дома или в зале?, 4. Какой у тебя рост?")


@bot.message_handler(func = lambda message: True)
def fitness(message):
    with open("fitness.json", "r") as file:
        bd = json.load(file)
    if str(message.chat.id) not in bd:
        bd[str(message.chat.id)] = {"progress": 0, "nickname": message.from_user.username, }
        with open("fitness.json", "w") as file:
            json.dump(bd, file)
    response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers={"Authorization": f"Bearer {fitnessAi}", "Content-Type": "application/json"}, json={
            "model": "openai/gpt-3.5-turbo",  # можно заменить на другую модель
            "messages": [{"role": "system", "content": "Ты умный помощник в фитнессе тебе придут через пробел данные пол, вес, вид тренировки и рост, а ты составь полноценный план тренировки на 3 месяца используя эти данные и диету, стань тренером экспертом с iq 180 дай полную тренировку и диету на 90 дней в виде списка."}, {"role": "user", "content": message.text}]})
    try:
        data = response.json()
        reply = data["choices"][0]['message']['content']
    except Exception as e:
        reply = "Ошибка"

    bot.send_message(message.chat.id, reply)

bot.polling()

