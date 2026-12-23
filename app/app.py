from flask import Flask, render_template_string
from calculator import add, subtract, multiply, divide

app = Flask(__name__)

@app.route("/")
def home():

    html = """
    <html>
    <head>
        <title>Python Calculator</title>
        <style>
            body {
                font-family: Arial;
                text-align: center;
                background: #f2f2f2;
                padding: 50px;
            }
            .container {
                background: white;
                padding: 30px;
                width: 400px;
                margin: auto;
                border-radius: 10px;
            }
            h1 {
                color: #333;
            }
            p {
                font-size: 20px;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <h1>Python Jenkins Pipeline</h1>
            <h2>Calculator Results</h2>

            <p>Addition: {{ add }}</p>
            <p>Subtraction: {{ subtract }}</p>
            <p>Multiplication: {{ multiply }}</p>
            <p>Division: {{ divide }}</p>
        </div>
    </body>
    </html>
    """

    return render_template_string(
        html,
        add=add(10, 20),
        subtract=subtract(20, 10),
        multiply=multiply(10, 5),
        divide=divide(20, 5)
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
