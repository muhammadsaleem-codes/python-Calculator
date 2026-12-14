
from flask import Flask, render_template, request
import ast
import operator

app = Flask(__name__)

buttons = [
    "C", "/", "*", "-",
    "7", "8", "9", "+",
    "4", "5", "6", ".",
    "1", "2", "3", "=",
    "0"
]

display = ""


def calculate(expression):
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv
    }

    def solve(node):
        if isinstance(node, ast.Expression):
            return solve(node.body)

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in operators:
            left = solve(node.left)
            right = solve(node.right)
            return operators[type(node.op)](left, right)

        raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")
    return solve(tree)


@app.route("/", methods=["GET", "POST"])
def home():
    global display

    if request.method == "POST":
        button = request.form.get("button")

        if button == "C":
            display = ""

        elif button == "=":
            try:
                display = str(calculate(display))
            except Exception:
                display = "Error"

        elif button in buttons:
            if display == "Error":
                display = ""

            display += button

    return render_template(
        "index.html",
        display=display,
        buttons=buttons
    )


if __name__ == "__main__":
    app.run(debug=True)
