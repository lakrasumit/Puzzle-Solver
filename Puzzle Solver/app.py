from flask import Flask, render_template, request
from solvers.nqueen_solver import solve_nqueen

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None

    if request.method == 'POST':
        puzzle_type = request.form['type']
        size = int(request.form.get('size', 8))

        if puzzle_type == 'nqueen':
            result = solve_nqueen(size)

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
