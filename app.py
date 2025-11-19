from flask import Flask, render_template

app = Flask(__name__)

# Sample tasks in memory
tasks = [
    {"id": 1, "title": "Acheter du pain", "done": False},
    {"id": 2, "title": "Réviser Flask", "done": True},
]

@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

if __name__ == "__main__":
    app.run(debug=True)
