import time
import requests
import logging
import os
import threading

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

TOKEN = "8269378886:AAG6JbZ-siX1csG8wIUsS4aXl7ywHX001u4"
ADMIN_ID = 8112745476  # Твой ID
API_URL = f"https://api.telegram.org/bot{TOKEN}"

# URL для пинга каждые 7 минут
PING_URL = "https://vasiliy-portfolio.vercel.app"
PING_INTERVAL = 7 * 60  # 7 минут в секундах

session = requests.Session()


def ping_url():
    """Пингует URL каждые 7 минут"""
    while True:
        try:
            response = requests.get(PING_URL, timeout=30)
            logger.info(f"✅ Ping to {PING_URL}: {response.status_code}")
        except Exception as e:
            logger.error(f"❌ Ping failed to {PING_URL}: {e}")
        time.sleep(PING_INTERVAL)


def timeit(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        duration = (time.perf_counter() - start) * 1000
        logger.info("%s took %.2f ms", func.__name__, duration)
        return result

    return wrapper


# === СОБЫТИЯ ===
user_states = {}  # user_id: {"step": "service", "data": {...}}
user_conversations = {}  # user_id: [{"role": "user"/"bot", "text": "..."}]

# === ТЕКСТЫ ===
GREETING = """
🚀 <b>Привет!</b>

Зачем вы здесь?

✅ Нужны клиенты для бизнеса?
✅ Хотите продавать больше?
✅ Нужен контент, но нет времени?

Я помогаю привлекать клиентов:
🎬 AI-видео | 📝 Тексты | 📊 Воронки

Выберите услугу:
"""

SERVICES = """
📌 <b>Выберите услугу:</b>

1️⃣ 🎬 <b>Сценарий для Reels</b> — от 500₽
   Готов за 1 день

2️⃣ 📝 <b>Продающий текст</b> — от 800₽
   Увеличу конверсию

3️⃣ 📊 <b>Воронка продаж</b> — от 3000₽
   Полный цикл

4️⃣ 🎥 <b>AI-видео</b> — от 1500₽
   За 1 час

5️⃣ 🎁 <b>Бесплатная консультация</b>
   Разберу задачу за 15 мин

6️⃣ 💡 <b>Почему я?</b>
"""

WHY = """
💡 <b>Почему выбирают меня:</b>

✅ Сертифицированный специалист
   (SMM Академия "Нейросети")

✅ AI-инструменты
   (быстрее в 5 раз)

✅ Работаю "под ключ"

✅ Быстро и качественно

---

"""

STEP_NAME = "📌 Как к вам обращаться?"
STEP_PHONE = "📱 Ваш номер телефона:"
STEP_DETAILS = "💬 Опишите вашу задачу (или напишите 'нет'):"

FINISH = """
✅ <b>{name}</b>, заявка принята!

📋 <b>План:</b>
1️⃣ Изучу вашу задачу
2️⃣ Подберу решение
3️⃣ Свяжусь за 30 минут

📱 <b>Пока ждёте:</b>
WhatsApp: +79144283973User: как запустить через Power SHell

GitHub Copilot: Optimizing tool selection...

Read [](file:///c%3A/bot/requirements.txt)

Configuring a Python Environment
Completed with input: {
  "resourcePath": "c:\\bot"
}

Производится создание виртуальной среды
Completed with input: {
  "resourcePath": "c:\\bot"
}


Completed with input: {
  "resourcePath": "c:\\bot",
  "reason": "cancelled"
}

Optimizing tool selection...

Производится установка requests>=2.0.0 в Python 3.14.3

Read [](file:///c%3A/bot/bot.py#1-1), lines 1 to 50

Производится установка requests в Python 3.14.3
Completed with input: {
  "packageList": [
    "requests"
  ],
  "resourcePath": "c:\\bot"
}

Производится получение сведений об исполняемом файле Python для Python 3.14.3
Completed with input: {
  "resourcePath": "c:\\bot"
}

Ran terminal command: C:/Users/Василий/.local/bin/python3.14.exe -m pip install requests
Completed with input: C:/Users/Василий/.local/bin/python3.14.exe -m pip install requests

Ran terminal command: C:/Users/Василий/.local/bin/python3.14.exe -c "import requests; print('requests installed')"
Completed with input: C:/Users/Василий/.local/bin/python3.14.exe -c "import requests; print('requests installed')"

Ran terminal command: C:/Users/Василий/.local/bin/python3.14.exe -m pip install --break-system-packages requests

Ran terminal command: C:/Users/Василий/.local/bin/python3.14.exe bot.py

Чтобы запустить скрипт bot.py через PowerShell, выполните следующие шаги:

1. Убедитесь, что Python установлен (в вашем случае используется версия 3.14.3 по пути python3.14.exe).
2. Установите зависимости из requirements.txt (если не установлены):  
   `C:/Users/Василий/.local/bin/python3.14.exe -m pip install --break-system-packages requests`
3. Перейдите в директорию проекта:  
   `cd c:\bot`
4. Запустите скрипт:  
   `C:/Users/Василий/.local/bin/python3.14.exe bot.py`

Бот запустится и будет работать в фоне, обрабатывая сообщения Telegram. Если возникнут ошибки, проверьте токен и подключение к интернету.

User:  как запускать бота через Power Shell какие команды вводить и их последовательность

GitHub Copilot: Optimizing tool selection...Чтобы запустить бота через PowerShell, выполните команды в указанной последовательности. Предполагается, что вы находитесь в директории проекта bot (если нет, перейдите с помощью `cd c:\bot`).

1. Установите зависимости (если не установлены):  
   `C:/Users/Василий/.local/bin/python3.14.exe -m pip install --break-system-packages requests`

2. Запустите бота:  
   `C:/Users/Василий/.local/bin/python3.14.exe bot.py`

Бот запустится и будет работать в фоне, обрабатывая сообщения Telegram. Для остановки нажмите Ctrl+C в терминале. Если бот уже запущен, он продолжит работу.

🔄 Напишите /start для новой заявки
"""

# === Функции для Telegram ===


@timeit
def get_updates(offset=None, timeout=15):
    params = {"timeout": timeout}
    if offset:
        params["offset"] = offset
    response = session.get(f"{API_URL}/getUpdates", params=params, timeout=timeout + 10)
    response.raise_for_status()
    data = response.json()
    if not data.get("ok"):
        raise RuntimeError("Telegram API error: %s" % data)
    return data.get("result", [])


@timeit
def send_message(chat_id, text, reply_markup=None):
    payload = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
    if reply_markup:
        payload["reply_markup"] = reply_markup
    response = session.post(f"{API_URL}/sendMessage", json=payload, timeout=10)
    response.raise_for_status()
    data = response.json()
    if not data.get("ok"):
        raise RuntimeError("Telegram API error: %s" % data)
    return data.get("result")


@timeit
def edit_message_text(chat_id, message_id, text, reply_markup=None):
    payload = {
        "chat_id": chat_id,
        "message_id": message_id,
        "text": text,
        "parse_mode": "HTML",
    }
    if reply_markup:
        payload["reply_markup"] = reply_markup
    response = session.post(f"{API_URL}/editMessageText", json=payload, timeout=10)
    response.raise_for_status()
    data = response.json()
    if not data.get("ok"):
        raise RuntimeError("Telegram API error: %s" % data)
    return data.get("result")


def save_lead(service, name, phone, details):
    with open("leads.txt", "a", encoding="utf-8") as f:
        f.write(f"---Новая заявка---\n")
        f.write(f"Услуга: {service}\n")
        f.write(f"Имя: {name}\n")
        f.write(f"Телефон: {phone}\n")
        f.write(f"Детали: {details}\n\n")
    logger.info(f"Заявка сохранена: {name} | {service}")


def get_keyboard_services():
    return {
        "inline_keyboard": [
            [{"text": "🎬 Сценарий Reels (500₽)", "callback_data": "s_reels"}],
            [{"text": "📝 Продающий текст (800₽)", "callback_data": "s_text"}],
            [{"text": "📊 Воронка (3000₽)", "callback_data": "s_funnel"}],
            [{"text": "🎥 AI-видео (1500₽)", "callback_data": "s_video"}],
            [{"text": "🎁 Консультация (бесплатно)", "callback_data": "s_free"}],
            [{"text": "💡 Почему я?", "callback_data": "why"}],
        ]
    }


def get_keyboard_why():
    return {
        "inline_keyboard": [
            [{"text": "◀️ Назад", "callback_data": "menu"}],
        ]
    }


def handle_callback(callback_data, chat_id, user_id, message_id):
    global user_states

    if callback_data == "why":
        edit_message_text(chat_id, message_id, WHY, get_keyboard_why())

    elif callback_data == "menu":
        edit_message_text(
            chat_id, message_id, GREETING + SERVICES, get_keyboard_services()
        )

    elif callback_data.startswith("s_"):
        services = {
            "s_reels": "Сценарий Reels",
            "s_text": "Продающий текст",
            "s_funnel": "Воронка продаж",
            "s_video": "AI-видео",
            "s_free": "Консультация",
        }
        user_states[user_id] = {"step": "name", "service": services[callback_data]}
        send_message(
            chat_id, f"📌 Выбрано: <b>{services[callback_data]}</b>\n\n{STEP_NAME}"
        )


def handle_message(message):
    global user_states, user_conversations
    chat_id = message["chat"]["id"]
    user_id = message["from"]["id"]
    text = message.get("text", "")
    username = message.get("from", {}).get("username", "без username")

    # === СОХРАНЯЕМ ПЕРЕПИСКУ ===
    if user_id not in user_conversations:
        user_conversations[user_id] = []
    user_conversations[user_id].append({"role": "user", "text": text})

    # === ОТВЕТ ПОЛЬЗОВАТЕЛЮ ===
    send_message(chat_id, f"Вы написали: {text}\nЯ отвечу в ближайшее время.")
    user_conversations[user_id].append(
        {"role": "bot", "text": f"Вы написали: {text}\nЯ отвечу в ближайшее время."}
    )

    # === ПЕРЕСЫЛКА СООБЩЕНИЙ АДМИНУ ===
    try:
        # Формируем историю переписки
        history_text = "📝 <b>История переписки:</b>\n\n"
        for msg in user_conversations[user_id]:
            role_emoji = "👤" if msg["role"] == "user" else "🤖"
            history_text += f"{role_emoji} {msg['text']}\n\n"

        admin_text = f"""
📩 Новое сообщение

👤 ID: {user_id}
📛 Username: @{username}
💬 Текст: {text}

{history_text}
---
🆔 <a href="tg://user?id={user_id}">Ответить пользователю</a>
"""
        requests.post(
            f"{API_URL}/sendMessage",
            json={"chat_id": ADMIN_ID, "text": admin_text, "parse_mode": "HTML"},
            timeout=5,
        )
    except Exception as e:
        logger.error(f"❌ Ошибка пересылки админу: {e}")
    # ======================================

    # Команда /start
    if text == "/start":
        user_states[user_id] = {"step": "start"}
        send_message(chat_id, GREETING + SERVICES, get_keyboard_services())
        return None, None

    # Команда /menu
    if text == "/menu":
        user_states[user_id] = {"step": "start"}
        send_message(chat_id, GREETING + SERVICES, get_keyboard_services())
        return None, None

    # Проверяем состояние пользователя
    state = user_states.get(user_id, {})
    step = state.get("step")

    if step == "name":
        user_states[user_id]["name"] = text
        user_states[user_id]["step"] = "phone"
        send_message(chat_id, STEP_PHONE)
        return None, None

    elif step == "phone":
        phone = text
        if not phone:
            contact = message.get("contact")
            if contact and contact.get("phone_number"):
                phone = contact["phone_number"]

        if not phone:
            send_message(
                chat_id,
                "📱 Пожалуйста, отправьте номер телефона текстом или поделитесь контактом.",
            )
            return None, None

        user_states[user_id]["phone"] = phone
        user_states[user_id]["step"] = "details"
        send_message(chat_id, STEP_DETAILS)
        return None, None

    elif step == "details":
        data = user_states[user_id]
        save_lead(
            data.get("service", "N/A"),
            data.get("name", "N/A"),
            data.get("phone", "N/A"),
            text,
        )
        send_message(chat_id, FINISH.format(name=data.get("name", "")))
        user_states[user_id] = {"step": "done"}
        return None, None

    # Если нет состояния - показываем меню
    if user_id not in user_states:
        user_states[user_id] = {"step": "start"}
        send_message(chat_id, GREETING + SERVICES, get_keyboard_services())
        return None, None

    return None, None


def main():
    logger.info("🚀 Starting Telegram bot...")
    logger.info(f"Bot token: {TOKEN[:20]}...")

    # Запускаем пинг URL в отдельном потоке
    ping_thread = threading.Thread(target=ping_url, daemon=True)
    ping_thread.start()
    logger.info(f"✅ Ping thread started: {PING_URL} every {PING_INTERVAL//60} minutes")

    # Проверяем подключение
    try:
        response = requests.get(f"{API_URL}/getMe", timeout=10)
        data = response.json()
        if data.get("ok"):
            logger.info(f"✅ Bot connected: @{data['result']['username']}")
        else:
            logger.error(f"❌ Bot error: {data}")

        # Устанавливаем команды бота
        commands = [
            {"command": "start", "description": "Запустить бота и показать меню услуг"},
            {"command": "menu", "description": "Показать меню услуг снова"},
        ]
        payload = {"commands": commands, "language_code": "ru"}  # Для русского меню
        response = requests.post(f"{API_URL}/setMyCommands", json=payload, timeout=10)
        if response.json().get("ok"):
            logger.info("✅ Bot commands set successfully")
        else:
            logger.warning("⚠️ Failed to set bot commands: %s", response.json())

    except Exception as e:
        logger.error(f"❌ Connection error: {e}")

    logger.info("Bot is ready to receive messages")

    offset = None

    while True:
        try:
            updates = get_updates(offset=offset, timeout=30)

            for update in updates:
                offset = update["update_id"] + 1

                # Обработка callback (нажатие кнопки)
                if "callback_query" in update:
                    callback = update["callback_query"]
                    query_id = callback["id"]
                    data = callback["data"]
                    chat_id = callback["message"]["chat"]["id"]
                    user_id = callback["from"]["id"]
                    message_id = callback["message"]["message_id"]

                    handle_callback(data, chat_id, user_id, message_id)

                    # Ответ на callback query
                    payload = {"callback_query_id": query_id}
                    requests.post(
                        f"{API_URL}/answerCallbackQuery", json=payload, timeout=5
                    )

                # Обработка сообщения
                elif "message" in update:
                    message = update["message"]
                    handle_message(message)

            if updates:
                logger.info(f"Processed {len(updates)} updates")

        except requests.exceptions.RequestException as exc:
            if (
                hasattr(exc, "response")
                and exc.response is not None
                and exc.response.status_code == 409
            ):
                logger.warning(
                    "Conflict error (409): Multiple bot instances detected. Waiting longer before retry."
                )
                time.sleep(30)  # Wait longer for conflict
            else:
                logger.warning("Network error: %s", exc)
                time.sleep(5)
        except Exception as exc:
            logger.error("Unexpected error: %s", exc, exc_info=True)
            time.sleep(5)


if __name__ == "__main__":
    main()
