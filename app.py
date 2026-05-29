
from flask import Flask, render_template, request, redirect
import json
from datetime import datetime
from pathlib import Path

app = Flask(__name__)

DATA_FILE = Path("data.json")


# -----------------------------------
# Load Data
# -----------------------------------
def load_data():

    if DATA_FILE.exists():

        with open(DATA_FILE, "r") as file:
            return json.load(file)

    return []


# -----------------------------------
# Save Data
# -----------------------------------
def save_data(data):

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# -----------------------------------
# Generate Smart Tasks
# -----------------------------------
def generate_tasks(subject, exam_date):

    all_topics = {

        "python": [

            "Python Introduction",
            "Installation and Setup",
            "Variables",
            "Data Types",
            "Type Casting",
            "User Input",
            "Operators",
            "Conditional Statements",
            "Loops",
            "Nested Loops",
            "Functions",
            "Lambda Functions",
            "Lists",
            "Tuples",
            "Sets",
            "Dictionaries",
            "String Manipulation",
            "List Comprehension",
            "File Handling",
            "Exception Handling",
            "Object Oriented Programming",
            "Inheritance",
            "Polymorphism",
            "Modules",
            "Packages",
            "Date and Time",
            "JSON",
            "APIs",
            "Virtual Environment",
            "SQLite",
            "Web Scraping",
            "NumPy Basics",
            "Pandas Basics",
            "Matplotlib",
            "Mini Project",
            "Final Revision"
        ],

        "java": [

            "Java Introduction",
            "JDK Setup",
            "Variables",
            "Data Types",
            "Operators",
            "If Else",
            "Loops",
            "Arrays",
            "Methods",
            "Classes",
            "Objects",
            "Constructors",
            "Inheritance",
            "Polymorphism",
            "Abstraction",
            "Interfaces",
            "Collections",
            "Exception Handling",
            "File Handling",
            "JDBC",
            "Mini Project",
            "Final Revision"
        ]
    }

    # -----------------------------------
    # Get Subject Topics
    # -----------------------------------
    subject_lower = subject.lower()

    topics = all_topics.get(
        subject_lower,
        ["Introduction", "Practice", "Revision"]
    )

    # -----------------------------------
    # Calculate Total Days
    # -----------------------------------
    today = datetime.today().date()

    exam = datetime.strptime(
        exam_date,
        "%Y-%m-%d"
    ).date()

    total_days = (exam - today).days

    if total_days <= 0:
        total_days = 1

    tasks = []

    # -----------------------------------
    # Smart Planning Logic
    # -----------------------------------
    topics_per_day = len(topics) / total_days

    topic_index = 0

    for day in range(1, total_days + 1):

        daily_topics = []

        count = round(topics_per_day)

        if count < 1:
            count = 1

        for _ in range(count):

            if topic_index < len(topics):

                daily_topics.append(
                    topics[topic_index]
                )

                topic_index += 1

        if daily_topics:

            tasks.append({

                "day": day,

                "topics": daily_topics,

                "completed": False
            })

    return tasks


# -----------------------------------
# Home Route
# -----------------------------------
@app.route("/")
def home():

    plans = load_data()

    return render_template(
        "index.html",
        plans=plans
    )


# -----------------------------------
# Add Plan
# -----------------------------------
@app.route("/add", methods=["POST"])
def add_plan():

    subject = request.form["subject"]

    exam_date = request.form["exam_date"]

    tasks = generate_tasks(
        subject,
        exam_date
    )

    data = load_data()

    data.append({

        "subject": subject,

        "exam_date": exam_date,

        "tasks": tasks
    })

    save_data(data)

    return redirect("/")


# -----------------------------------
# Delete Plan
# -----------------------------------
@app.route("/delete/<int:index>")
def delete_plan(index):

    data = load_data()

    if 0 <= index < len(data):

        data.pop(index)

        save_data(data)

    return redirect("/")


# -----------------------------------
# Run App
# -----------------------------------
if __name__ == "__main__":

    app.run(debug=True)