from flask import *

app = Flask(__name__)

@app.route('/')
def home_page():
    print('diga ai')
    return 'oi'

app.run()