from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def about():
    return render_template("index.html")

@app.route("/bookings", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        full_name = request.form.get("full_name")
        room = request.form.get("room")
        date = request.form.get("date")
        equipment1 = request.form.get("equipment1")
        equipment2 = request.form.get("equipment2")
        equipment3 = request.form.get("equipment3")
        return render_template("confirm_booking.html", full_name=full_name, room=room, date=date, equipment1=equipment1, equipment2=equipment2, equipment3=equipment3)

    return render_template("bookings.html")


if __name__ == '__main__':
    app.run(debug=True)