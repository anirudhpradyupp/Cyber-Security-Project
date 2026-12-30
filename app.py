from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>welcome to shopifieee!</h1>
    <p>Your online shopping website is starting.</p>
    """
if __name__ == "__main__":
    app.run(debug=True)