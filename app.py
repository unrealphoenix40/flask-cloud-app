import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    secret = os.environ.get("MY_SECRET_MESSAGE", "нет переменной")
    return f"Hello! Приложение работает в облаке. Переменная: {secret}"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
