
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Academic Analyzer</title>
    <style>
        body {
            font-family: Arial;
            background: #eef2ff;
            text-align: center;
            padding: 30px;
        }
        .container {
            background: white;
            padding: 25px;
            max-width: 450px;
            margin: auto;
            border-radius: 15px;
            box-shadow: 0 4px 15px #ccc;
        }
        input {
            width: 90%;
            padding: 10px;
            margin: 8px;
            border: 1px solid #aaa;
            border-radius: 6px;
        }
        button {
            background: #4338ca;
            color: white;
            padding: 12px 25px;
            border: none;
            border-radius: 7px;
            cursor: pointer;
        }
        .result {
            background: #e0e7ff;
            padding: 15px;
            margin-top: 20px;
            border-radius: 10px;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Student Academic Analyzer</h1>
    <p>Analyze your academic performance</p>

    <form method="POST">
        <input type="text" name="name" placeholder="Student Name" required>
        <input type="number" name="english" placeholder="English Marks" min="0" max="100" required>
        <input type="number" name="maths" placeholder="Mathematics Marks" min="0" max="100" required>
        <input type="number" name="python" placeholder="Python Marks" min="0" max="100" required>
        <input type="number" name="physics" placeholder="Physics Marks" min="0" max="100" required>
        <input type="number" name="chemistry" placeholder="Chemistry Marks" min="0" max="100" required>
        <button type="submit">Analyze Performance</button>
    </form>

    {% if result %}
    <div class="result">
        <h2>Academic Result</h2>
        <p>Student: {{ result.name }}</p>
        <p>Total Marks: {{ result.total }} / 500</p>
        <p>Percentage: {{ result.percentage }}%</p>
        <p>Grade: {{ result.grade }}</p>
        <p>Status: {{ result.status }}</p>
    </div>
    {% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        try:
            marks = [
                int(request.form.get(subject, ""))
                for subject in ["english", "maths", "python", "physics", "chemistry"]
            ]

            if not name or any(mark < 0 or mark > 100 for mark in marks):
                raise ValueError

            total = sum(marks)
            percentage = total / 5

            if percentage >= 90:
                grade = "A+"
            elif percentage >= 80:
                grade = "A"
            elif percentage >= 70:
                grade = "B"
            elif percentage >= 50:
                grade = "C"
            else:
                grade = "D"

            status = "Pass" if all(mark >= 35 for mark in marks) else "Needs Improvement"

            result = {
                "name": name,
                "total": total,
                "percentage": percentage,
                "grade": grade,
                "status": status
            }

        except ValueError:
            result = {
                "name": "Invalid input",
                "total": "-",
                "percentage": "-",
                "grade": "-",
                "status": "Enter valid marks between 0 and 100"
            }

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    app.run(debug=True)
