from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Configure SQLite database

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///feedback.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)



# Model





class Feedback(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    message = db.Column(db.Text, nullable=False)





# Create DB on first run

with app.app_context():

    if not os.path.exists('feedback.db'):

        db.create_all()



# Routes





@app.route('/')

def index():

    feedback = Feedback.query.all()

    return render_template("index.html", feedback=feedback)





@app.route('/submit', methods=['POST'])

def submit():

    name = request.form['name']

    message = request.form['message']

    new_feedback = Feedback(name=name, message=message)

    db.session.add(new_feedback)

    db.session.commit()

    return jsonify({'status': 'success', 'feedback': {'name': name, 'message': message}})


if __name__ == '__main__':

    app.run(debug=True)

