import os
import threading
from flask import Flask
from bot import main  # замените на ваше имя файла и функцию запуска

flask_app = Flask(__name__)


@flask_app.route("/")
def home():
    return "Бот работает!"


@flask_app.route("/health")
def health():
    return "OK"


def run_bot():
    # Здесь запускается ваш основной бот (функция, которая вызывает polling)
    main()


if __name__ == "__main__":
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.start()

    port = int(os.environ.get("PORT", 5000))
    flask_app.run(host="0.0.0.0", port=port)
