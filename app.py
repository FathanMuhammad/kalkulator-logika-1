from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def logic_calculator():
    result = None

    if request.method == 'POST':
        a = request.form.get('a')
        b = request.form.get('b')
        operator = request.form.get('operator')

        def to_bool(value):
            return value in ['1', 'true', 'True']

        a = to_bool(a)
        b = to_bool(b)

        if operator == 'AND':
            result = a and b
        elif operator == 'OR':
            result = a or b
        elif operator == 'XOR':
            result = a != b
        elif operator == 'NAND':
            result = not (a and b)
        elif operator == 'NOR':
            result = not (a or b)
        elif operator == 'XNOR':
            result = a == b
        else:
            result = "Operator tidak dikenali"

        result = int(result)

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
