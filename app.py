from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

job_base_salary = {
    "Software Engineer": 40000,
    "Data Scientist": 50000,
    "Product Manager": 60000,
    "UI/UX Designer": 35000,
    "DevOps Engineer": 55000
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    experience = float(data["experience"])
    job_role = data["job_role"]

    base_salary = job_base_salary.get(job_role, 30000)
    predicted_salary = base_salary + (experience * 8000)

    return jsonify({
        "job_role": job_role,
        "predicted_salary": predicted_salary
    })

if __name__ == "__main__":
    app.run(debug=True)
