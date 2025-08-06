from flask import Flask, request, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('')
def index()
    return render_template('index.html')

@app.route('upload', methods=['POST'])
def upload()
    return Uploaded and translated successfully!

if __name__ == '__main__'
    app.run(host='0.0.0.0', port=10000)
