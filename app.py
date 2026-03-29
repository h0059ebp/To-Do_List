from flask import Flask, render_template, request



app = Flask(__name__)

tasks = []

class Task:
    def __init__(self, Name, Completed = False):
        self.name = Name
        self.completed = Completed

    def __str__(self):
        return f"Task: {self.name}\nCompleted: {self.completed}"

    def complete(self):
        self.completed = True

@app.route('/')
def hello_world():  # put application code here
    return render_template('index.html')

@app.route('/add', methods=['POST'])
def add_task():
    task_name = request.form.get('task')
    task = Task(task_name)
    tasks.append(task)
    return render_template('index.html', tasks=tasks)

def present_tasks():
    return render_template('index.html', tasks=tasks)

@app.route('/view', methods=['GET'])
def view_tasks():
    print(tasks)
    return render_template('view.html', tasks=tasks)




if __name__ == '__main__':
    app.run()

