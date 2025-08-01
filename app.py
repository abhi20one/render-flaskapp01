from flask import Flask

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return "Welcome to the Flask app! this app is running or render"

if __name__ == '__main__':
    app.run()