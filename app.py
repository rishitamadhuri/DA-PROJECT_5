from flask import Flask, render_template, request, redirect
from model import predict_age_group

app = Flask(__name__)

people = []

@app.route('/')
def home():
    return render_template(
        'index.html',
        people=people
    )

@app.route('/add', methods=['POST'])
def add():

    name = request.form['name']
    age = int(request.form['age'])

    category = predict_age_group(age)

    people.append({
        "name": name,
        "age": age,
        "category": category
    })

    return redirect('/')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    if request.method == 'POST':

        name = request.form['name']
        age = int(request.form['age'])

        category = predict_age_group(age)

        people[id] = {
            "name": name,
            "age": age,
            "category": category
        }

        return redirect('/')

    return render_template(
        'edit.html',
        person=people[id],
        id=id
    )


@app.route('/delete/<int:id>')
def delete(id):

    people.pop(id)

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)