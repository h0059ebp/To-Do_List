from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():  # put application code here
    return 'Hello Worlffd!'


if __name__ == '__main__':
    app.run()

