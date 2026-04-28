# Telegram Bot

Простой Python Telegram бот с использованием HTTP API и polling.

## Установка

1. Установите зависимости:

```powershell
py -m pip install -r requirements.txt
```

2. Запустите бота:

```powershell
py bot.py
```

## Поведение

- `/start` отвечает приветствием и упоминает /help
- `/help` показывает доступные команды и описание бота
- Любое текстовое сообщение повторяется с "Эхо: ..."
- Бот логирует время выполнения ключевых функций (`get_updates`, `handle_message`, `send_message`).
