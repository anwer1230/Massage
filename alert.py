from telethon import TelegramClient, events
import re

# ضع بياناتك هنا
api_id = 22043994
api_hash = "56f64582b363d367280db96586b97801"

# أنشئ جلسة جديدة مرتبطة برقمك
client = TelegramClient("my_account", api_id, api_hash)

# الكلمات اللي تبي يراقبها
keywords = [
    "ابي مساعدة",
    "عندي اختبار",
    "عندي امتحان",
    "من يسوي سكليف",
    "ابي سكليف",
    "ابي عذر",
    "عندي واجب",
    "عندي اسايمنت",
    "من يقدر",
    "تعرفون شخص",
    "من عندة احد مضمون",
    "ابي مختص"
]

@client.on(events.NewMessage)
async def handler(event):
    text = event.raw_text.lower()
    for word in keywords:
        if word in text:
            sender = await event.get_sender()
            chat = await event.get_chat()
            try:
                group_link = f"https://t.me/c/{chat.id}/{event.id}"
            except:
                group_link = "رابط غير متاح"

            message = f"""
🚨 تنبيه!
الكلمة المطابقة: {word}

👤 المرسل: {getattr(sender, 'username', 'بدون يوزر')}
📝 الرسالة: {event.raw_text}
⏰ الوقت: {event.date}
🔗 المجموعة: {group_link}
"""
            # يرسل التنبيه لمحادثتك الخاصة (سلف)
            await client.send_message("me", message)
            break

print("🔎 جاري تشغيل المراقبة...")
client.start()
client.run_until_disconnected()

