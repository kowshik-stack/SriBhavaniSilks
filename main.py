from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to SriBhavaniSilks!</h1>
    <h2>Traditional Indian Textiles</h2>
    <p>Discover beautiful sarees and dresses.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)