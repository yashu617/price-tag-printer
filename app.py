from flask import Flask, send_file
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route('/')
def index():
    return send_file(os.path.join(BASE_DIR, 'index.html'))


if __name__ == '__main__':
    app.run(debug=True, port=5001, use_reloader=False)
