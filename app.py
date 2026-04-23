from flask import Flask, render_template, request, redirect

app = Flask(__name__)

FILE = "students.txt"


@app.route("/")
def index():
    students = []
    try:
        with open(FILE, "r") as f:
            for line in f:
                name, age, course = line.strip().split(",")
                students.append((name, age, course))
    except FileNotFoundError:
        pass

    return render_template("index.html", students=students)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        course = request.form["course"]

        with open(FILE, "a") as f:
            f.write(f"{name},{age},{course}\n")

        return redirect("/")

    return render_template("add.html")


@app.route("/search", methods=["GET", "POST"])
def search():
    results = []

    if request.method == "POST":
        keyword = request.form["keyword"]

        try:
            with open(FILE, "r") as f:
                for line in f:
                    name, age, course = line.strip().split(",")
                    if keyword.lower() in name.lower():
                        results.append((name, age, course))
        except FileNotFoundError:
            pass

    return render_template("search.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)