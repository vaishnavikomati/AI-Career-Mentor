from flask import Flask, render_template, request
from recommendation import recommend

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    skills = request.form.get("skills").lower().split(",")
    result = recommend(skills)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)