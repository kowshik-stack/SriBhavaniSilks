
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>SriBhavaniSilks</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    font-family: Georgia, serif;
    background: #fffaf0;
    color: #4b1720;
}
header {
    background: #6b1020;
    color: white;
    padding: 22px;
    text-align: center;
}
header h1 { margin: 0; font-size: 32px; }
nav {
    background: #f3dfb5;
    padding: 14px;
    text-align: center;
}
nav a {
    color: #6b1020;
    text-decoration: none;
    margin: 12px;
    font-weight: bold;
}
.hero {
    text-align: center;
    padding: 75px 20px;
    background: linear-gradient(135deg, #7b1727, #b65b35, #e3b96b);
    color: white;
}
.hero h2 { font-size: 38px; }
.hero p { font-size: 19px; }
.hero button {
    background: #f6d98b;
    color: #54101b;
    border: none;
    padding: 14px 28px;
    border-radius: 5px;
    font-size: 16px;
    cursor: pointer;
}
.section {
    padding: 35px 20px;
    text-align: center;
}
.products {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 20px;
}
.product {
    background: white;
    width: 230px;
    padding: 20px;
    border: 1px solid #e7c98c;
    border-radius: 10px;
}
.product .photo {
    height: 160px;
    background: linear-gradient(135deg, #7b1727, #e4bd77);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 55px;
    border-radius: 7px;
}
.product h3 { color: #75182a; }
footer {
    background: #54101b;
    color: white;
    text-align: center;
    padding: 25px;
}
</style>
</head>
<body>

<header>
    <h1>🌸 SriBhavaniSilks 🌸</h1>
    <p>Tradition • Elegance • Quality</p>
</header>

<nav>
    <a href="#home">Home</a>
    <a href="#collections">Collections</a>
    <a href="#about">About Us</a>
    <a href="#contact">Contact</a>
</nav>

<section class="hero" id="home">
    <h2>Celebrate Every Moment With Silk</h2>
    <p>Discover the beauty of traditional Indian textiles.</p>
    <button onclick="document.getElementById('collections').scrollIntoView()">
        Explore Collection
    </button>
</section>

<section class="section" id="collections">
    <h2>Our Collections</h2>
    <p>Traditional styles for every special occasion</p>

    <div class="products">
        <div class="product">
            <div class="photo">🌺</div>
            <h3>Kanchipuram Sarees</h3>
            <p>Traditional silk elegance</p>
        </div>

        <div class="product">
            <div class="photo">🌸</div>
            <h3>Cotton Sarees</h3>
            <p>Beautiful everyday collections</p>
        </div>

        <div class="product">
            <div class="photo">🌼</div>
            <h3>Designer Sarees</h3>
            <p>Elegant festive collections</p>
        </div>
    </div>
</section>

<section class="section" id="about">
    <h2>About SriBhavaniSilks</h2>
    <p>Bringing traditional Indian textile beauty to your home.</p>
</section>

<section class="section" id="contact">
    <h2>Contact Us</h2>
    <p>Welcome to SriBhavaniSilks!</p>
</section>

<footer>
    <p>© 2026 SriBhavaniSilks. All Rights Reserved.</p>
</footer>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(debug=True)
