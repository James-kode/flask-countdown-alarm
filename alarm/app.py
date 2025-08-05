import os
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    countdown_time = None
    if request.method == 'POST':
        countdown_time = int(request.form['seconds'])
    return render_template('index.html', countdown_time=countdown_time)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)

