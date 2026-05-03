from flask import Flask, render_template

app = Flask(__name__)

jobs = [
    {"id": 1,
        "title": "Professional Mermaid",
        "category": "Entertainment",
        "salary": "$30,000 - $80,000",
        "is_remote": False,
        "danger_level": "Low",
        "img": "job1.jpg",
        "description": "Perform at aquariums, pools, events and birthday parties wearing a silicone mermaid tail. Requires strong swimming skills and breath control."
    },
    {"id": 2,
        "title": "Iceberg Mover",
        "category": "Extreme",
        "salary": "$60,000 - $120,000",
        "is_remote": False,
        "danger_level": "High",
        "img": "job2.jpg",
        "description": "Work on ships that tow massive icebergs away from oil platforms and shipping lanes in the North Atlantic. One of the most physically demanding jobs on Earth."
    },
    {"id": 3,
        "title": "Professional Sleeper",
        "category": "Research",
        "salary": "$15,000 - $30,000",
        "is_remote": True,
        "danger_level": "Low",
        "img": "job3.jpg",
        "description": "Sleep in hospitals and sleep labs while scientists monitor your brain waves, breathing, and body movements. Used for sleep disorder research."
    },
    {"id": 4,
        "title": "Snake Milker",
        "category": "Science",
        "salary": "$40,000 - $70,000",
        "is_remote": False,
        "danger_level": "High",
        "img": "job4.jpg",
        "description": "Extract venom from venomous snakes by hand. The venom is used to produce antivenom that saves thousands of lives each year."
    },
    {"id": 5,
        "title": "Odor Tester",
        "category": "Research",
        "salary": "$25,000 - $50,000",
        "is_remote": False,
        "danger_level": "Low",
        "img": "job5.jpg",
        "description": "Professionally sniff armpits, feet, and mouths for deodorant and toothpaste companies to test how well their products work."
    },
    {"id": 6,
        "title": "Paranormal Investigator",
        "category": "Entertainment",
        "salary": "$20,000 - $45,000",
        "is_remote": False,
        "danger_level": "Medium",
        "img": "job6.jpg",
        "description": "Investigate allegedly haunted locations using scientific equipment. Work with TV shows, homeowners, and research organizations."
    },
]


@app.route("/")
def home():
    return render_template("index.html", jobs=jobs)


@app.route("/job/<int:job_id>")
def view_job(job_id):
    for job in jobs:
        if job["id"] == job_id:
            return render_template("job_details.html", job=job)
    return render_template("not_found.html", message="Job not found"), 404


@app.route("/category/<category>")
def show_category(category):
    filtered = [job for job in jobs if job["category"].lower() == category.lower()]
    if not filtered:
        return render_template("not_found.html", message=f"No jobs found in category: {category}"), 404
    return render_template("category.html", jobs=filtered, category=category)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


app.run(debug=True)
