from flask import Flask, render_template, request,session,redirect,flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "mysecretkey123"
conn = sqlite3.connect("database/quiz.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS quiz_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT,
    score INTEGER,
    percentage REAL,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", 
methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database/quiz.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session["email"] = email
            return render_template("dashboard.html")
        else:
            return "Invalid Email or Password"

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database/quiz.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        flash("Registration Successful! please login.")
        return redirect("/login")

    return render_template("register.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

@app.route("/result",
methods=["POST"])
def result():
    score = 0

    if request.form.get("q1") == "B":
        score += 1
    if request.form.get("q2") == "C":
        score += 1
    if request.form.get("q3") == "C":
        score += 1
    if request.form.get("q4") == "B":
        score += 1
    if request.form.get("q5") == "B":
        score += 1
    if request.form.get("q6") == "C":
        score += 1
    if request.form.get("q7") == "B":
        score += 1
    if request.form.get("q8") == "C":
        score += 1
    if request.form.get("q9") == "C":
        score += 1
    if request.form.get("q10") == "C":
        score += 1
    if request.form.get("q11") == "C":
        score += 1
    if request.form.get("q12") == "C":
        score += 1
    if request.form.get("q13") == "C":
        score += 1
    if request.form.get("q14") == "B":
        score += 1
    if request.form.get("q15") == "B":
        score += 1
    if request.form.get("q16") == "C":
        score += 1
    if request.form.get("q17") == "B":
        score += 1
    if request.form.get("q18") == "C":
        score += 1
    if request.form.get("q19") == "C":
        score += 1
    if request.form.get("q20") == "B":
        score += 1
    if request.form.get("q21") == "B":
        score += 1
    if request.form.get("q22") == "C":
        score += 1
    if request.form.get("q23") == "B":
        score += 1
    if request.form.get("q24") == "C":
        score += 1
    if request.form.get("q25") == "C":
        score += 1
    if request.form.get("q26") == "D":
        score += 1
    if request.form.get("q27") == "C":
        score += 1
    if request.form.get("q28") == "B":
        score += 1
    if request.form.get("q29") == "C":
        score += 1
    if request.form.get("q30") == "B":
        score += 1
    if request.form.get("q31") == "D":
        score += 1
    if request.form.get("q32") == "C":
        score += 1
    if request.form.get("q33") == "B":
        score += 1
    if request.form.get("q34") == "C":
        score += 1
    if request.form.get("q35") == "B":
        score += 1
    if request.form.get("q36") == "B":
        score += 1
    if request.form.get("q37") == "C":
        score += 1
    if request.form.get("q38") == "B":
        score += 1
    if request.form.get("q39") == "B":
        score += 1
    if request.form.get("q40") == "C":
        score += 1
    percentage = (score / 40) * 100
    conn = sqlite3.connect("database/quiz.db")
    cursor = conn.cursor()

    print("Email:",session.get("email"))
    print("Score:", score)
    print("Percentage:", percentage)


    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        "INSERT INTO quiz_results (email, score, percentage, date) VALUES (?, ?, ?, ?)",
        (session["email"], score, percentage, current_time)
    )

    conn.commit()
    print("Rows inserted:", cursor.rowcount)
    conn.close() 
    return render_template("result.html",score=score,percentage=percentage)

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/view_scores")
def view_scores():
    conn = sqlite3.connect("database/quiz.db")
    cursor = conn.cursor()

    cursor.execute("SELECT email, score, percentage, date FROM quiz_results")
    results = cursor.fetchall()
    print(results)
    conn.close()

    formatted_results = []
    for row in results:
        dt = datetime.strptime(row[3], "%Y-%m-%d %H:%M:%S")
        formatted_date = dt.strftime("%d-%m-%Y %I:%M:%S %p")
        formatted_results.append((row[0], row[1], row[2], formatted_date))

    return render_template("view_scores.html", results=formatted_results)


@app.route("/admin",
methods=["GET", "POST"])
def admin():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            return redirect("/admin_dashboard")

        return "Invalid Admin Credentials"

    return render_template("admin_login.html")

@app.route("/leaderboard")
def leaderboard():

    conn = sqlite3.connect("database/quiz.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT email, score, percentage
        FROM quiz_results
        ORDER BY score DESC, percentage DESC
        LIMIT 10
    """)

    leaders = cursor.fetchall()

    conn.close()

    return render_template("leaderboard.html", leaders=leaders)

@app.route("/change_password", methods=["GET", "POST"])
def change_password():

    if request.method == "POST":

        new_password = request.form["new_password"]

        conn = sqlite3.connect("database/quiz.db")
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE users SET password=? WHERE email=?",
            (new_password, session["email"])
        )

        conn.commit()
        conn.close()

        flash("Password Changed Successfully! new password")
        return redirect("/dashboard")
        
    return render_template("change_password.html")

@app.route("/profile")
def profile():

    conn = sqlite3.connect("database/quiz.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name, email FROM users WHERE email=?",
        (session["email"],)
    )

    user = cursor.fetchone()

    conn.close()

    return render_template("profile.html", user=user)



@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")
    
if __name__ == "__main__":
    app.run(debug=True)