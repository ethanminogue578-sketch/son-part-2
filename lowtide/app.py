import sqlite3
from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
DATABASE = "booking_database.db"
 
def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

@app.route("/")
def about():
    return render_template("index.html")

@app.route("/bookings", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        room = request.form.get("room")

        connection = get_db()
        connection.execute(
        "INSERT INTO items (full_name, email, room, date) VALUES (?, ?, ?)",
        (full_name, email, room),
        )
        connection.commit()
        connection.close()

        return redirect(url_for("confirm_booking"))
    
    return render_template("bookings.html")
 
@app.route("/confirm_booking")
def items():
    connection = get_db()
    rows = connection.execute("SELECT * FROM bookings").fetchall()
    connection.close()
    return render_template("confirm_booking.html", items=rows)


if __name__ == '__main__':
    app.run(debug=True)