from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        choice = request.form["choice"]

        if choice == "fine":
            message = "yayy im glad :3"

        elif choice == "not_fine":
            message = "bad day? well.. i hope this makes yo day a bit better :>"
            

    return render_template("index.html", message=message)

@app.route("/part2", methods=["GET", "POST"])
def part2():

    if request.method == "POST":
        choice = request.form["choice"]

        if choice == "yes":
            return render_template("part2_yes.html")

        elif choice == "no":
            return render_template("part2_no.html")

    return render_template("part2.html")

@app.route("/part3")
def part3():
    return render_template("part3.html")


@app.route("/part4", methods=["GET", "POST"])
def part4():

    message = ""

    if request.method == "POST":
        choice = request.form["choice"]

        if choice == "irl":
            message = "OKEYS *^________^* dm me ig :>"

        elif choice == "yes":
            message = "ummmmm date with ALOT of question marks???????? :> NO PRESSURE"

        elif choice == "no":
            message = "its okeyss!!! thanks for being honest^^"

    return render_template("part4.html", message=message)

if __name__ == "__main__":
    app.run()