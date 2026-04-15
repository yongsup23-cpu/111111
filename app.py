from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "출석 프로그램 정상 실행됨!"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
