#!/usr/bin/env python3
import telebot
import re
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

TOKEN = "7714892937:AAEW7f04p5Lp2Ik0kskFNA47jBWY1dphy04"
bot = telebot.TeleBot(TOKEN, threaded=False)

@bot.message_handler(commands=['start', 'помощь'])
def start(m):
    bot.reply_to(m, """ГДЗ БОТ 8 КЛАСС — ФИНАЛ 2025

алгебра 400
геометрия 431
русский 116
химия 10 8
химия практическая 5
физика 1 7
физика повторение 40
физика лабораторная 4
информатика 1.3 10""")

@bot.message_handler(func=lambda m: True)
def all(m):
    text = m.text.lower().strip()
    nums = re.findall(r'\d+\.?\d*', text)

    reply = None

    if "информатика" in text and len(nums) >= 2:
        section = nums[0] if '.' in nums[0] else ".".join(nums[:-1])
        zad = nums[-1]
        section_hyphen = section.replace('.', '-')
        reply = f"Информатика 8 кл, §{section}, №{zad}\nhttps://reshak.ru/otvet/reshebniki.php?otvet={section_hyphen}/{zad}&predmet=bosova8&simple=1"

    elif "физика" in text:
        if "лабораторная" in text and nums:
            reply = f"Физика 8 кл, Лабораторная №{nums[0]}\nhttps://reshak.ru/otvet/reshebniki.php?otvet=lab/{nums[0]}&predmet=perishkin_ivanov8&simple=1"
        elif "повторение" in text and nums:
            reply = f"Физика 8 кл, Повторение №{nums[0]}\nhttps://reshak.ru/otvet/reshebniki.php?otvet=povtor/{nums[0]}&predmet=perishkin_ivanov8&simple=1"
        elif len(nums) >= 2:
            reply = f"Физика 8 кл, §{nums[0]}, вопрос {nums[1]}\nhttps://reshak.ru/otvet/reshebniki.php?otvet={nums[0]}/{nums[1]}&predmet=perishkin_ivanov8&simple=1"

    elif "химия" in text:
        if "практическая" in text and nums:
            reply = f"Химия 8 кл, Практическая №{nums[0]}\nhttps://reshak.ru/otvet/reshebniki.php?otvet=prakt/{nums[0]}&predmet=ostroumov8&simple=1"
        elif len(nums) >= 2:
            reply = f"Химия 8 кл, §{nums[0]}, задание {nums[1]}\nhttps://reshak.ru/otvet/reshebniki.php?otvet=par/{nums[0]}/{nums[1]}&predmet=ostroumov8&simple=1"

    elif nums:
        n = nums[0].replace('.', '')
        if "алгебра" in text:
            reply = f"Алгебра 8 кл, №{n}\nhttps://reshak.ru/otvet/reshebniki.php?otvet={n}&predmet=merzlyak8&simple=1"
        elif "геометрия" in text:
            reply = f"Геометрия 8 кл, №{n}\nhttps://reshak.ru/otvet/reshebniki.php?otvet={n}&predmet=merzlyak_geo8&simple=1"
        elif "русский" in text:
            reply = f"Русский язык 8 кл, №{n}\nhttps://reshak.ru/otvet/reshebniki.php?otvet={n}&predmet=barh_new8&simple=1"

    if reply:
        bot.reply_to(m, reply)
    else:
        bot.reply_to(m, "Не понял. Пример:\nинформатика 2.1 8\nфизика 3 45\nалгебра 777")

print("ЭТО РЕАЛЬНО ФИНАЛЬНАЯ ВЕРСИЯ — БОЛЬШЕ НИ ОДНОЙ ОШИБКИ")
bot.infinity_polling(timeout=20, long_polling_timeout=20)
