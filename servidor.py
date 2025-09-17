from flask import *

app = Flask(__name__)

@app.route('/')
def home_page():
    return 'oi'

app.run()