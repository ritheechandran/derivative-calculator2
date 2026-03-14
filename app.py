from flask import Flask, render_template, request, jsonify
from sympy import symbols, diff, sympify, latex

app = Flask(__name__)
x = symbols('x')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    func_input = data.get("function", "")
    try:
        func = sympify(func_input)
        first_derivative = diff(func, x)
        second_derivative = diff(first_derivative, x)
        third_derivative = diff(second_derivative, x)
        return jsonify({
            "first": latex(first_derivative),
            "second": latex(second_derivative),
            "third": latex(third_derivative)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)