from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("coffee.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    conn = get_db()
    coffees = conn.execute("SELECT * FROM coffee").fetchall()
    conn.close()
    return render_template("index.html", coffees=coffees)

@app.route("/vote/<int:id>")
def vote(id):
    conn = get_db()

    conn.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)