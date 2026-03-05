from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return 'hello kris er kul'

@app.route('/hei')
def hei():
    return 'kris er kul yes yes'
