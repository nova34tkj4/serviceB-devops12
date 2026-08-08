from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return {"message": "Hello from Flask on port 4000!"}

if __name__ == '__main__':
    # Set the port to 4000 here
    app.run(host='0.0.0.0', port=4000, debug=True)
