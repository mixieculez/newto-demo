from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.db'
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    done = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"{self.name}"

with app.app_context():
    db.drop_all()
    db.create_all()

@app.route('/')
def index():
    return 'Hello World!'

@app.route('/todos')
def get_todos():
    todos = Todo.query.all()
    return [{"id": todo.id, "name": todo.name, "done": todo.done} for todo in todos]

@app.route('/todos/<int:id>')
def get_todo(id):
    todo = Todo.query.get_or_404(id)
    return {"todo": todo.name}

@app.route('/todos/<int:id>', methods=['PUT'])
def update_todo(id, todo=None):
    todo = Todo.query.get_or_404(id)
    data = request.get_json()
    if 'name' in data:
        todo.name = data['name']
    if 'done' in data:
        todo.done = data['done']
    db.session.commit()
    return {"id": todo.id, "name": todo.name, "done": todo.done}

@app.route('/todos', methods=['POST'])
def add_todo():
    new_todo = Todo(name=request.json['name'])
    db.session.add(new_todo)
    db.session.commit()
    return {"id": new_todo.id}

@app.route('/todos/<int:id>', methods=['DELETE'])
def delete_todo(id):
    todo = Todo.query.get_or_404(id)
    db.session.delete(todo)
    db.session.commit()
    return {"message": "Todo deleted successfully"}, 200