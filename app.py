from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        age = request.form.get("age")
        gender = request.form.get("gender")
        course = request.form.get("course")

        return f"""
        <h2>Registration Successful</h2>
        Name: {name}<br>
        Email: {email}<br>
        Age: {age}<br>
        Gender: {gender}<br>
        Course: {course}
        """

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)