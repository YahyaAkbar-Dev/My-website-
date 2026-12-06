from flask import Flask, render_template

app = Flask(__name__)

site_data = {
    "brand_name": "My First Website",
    "headline": "Welcome to My Python Web App",
    "subheadline": "I built this online with Python and Flask.",
    "services": [
        {"title": "Service One", "desc": "Describe your first service or feature here."},
        {"title": "Service Two", "desc": "Describe your second service or feature here."},
        {"title": "Service Three", "desc": "Describe your third service or feature here."}
    ]
}

@app.route("/")
def home():
    return render_template("index.html", data=site_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
