from flask import Flask, request

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']

    print("Name:", name)
    print("Email:", email)

    return "Data submitted successfully"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)