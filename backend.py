from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# --- MySQL connection ---
db_config = {
    "host": "localhost",
    "user": "root",        # change to your MySQL username
    "password": "Postbox123",# change to your MySQL password
    "database": "euphoria"
}

@app.route("/")
def form():
    return render_template("register.html")

@app.route("/register", methods=["POST"])
def register():
    fullName = request.form.get("fullName")
    collegeName = request.form.get("collegeName")
    department = request.form.get("department")
    yearOfStudy = request.form.get("yearOfStudy")
    email = request.form.get("email")
    phone = request.form.get("phone")
    events = ", ".join(request.form.getlist("events"))

    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    sql ="INSERT INTO participants (name, college, dept, year, email, phone, event) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    values = (name, college, dept, year, email, phone, event)
    cursor.execute(sql, values)
    conn.commit()
    cursor.close()
    conn.close()

    return f"<h2 style='color:red;'>Registration Successful for {fullName}!</h2><a href='/'>Back</a>"

if __name__ == "__main__":
    app.run(debug=True)
