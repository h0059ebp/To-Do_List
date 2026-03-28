
class Task:
    def __init__(self, Name, Completed = False):
        self.name = Name
        self.completed = Completed

    def __str__(self):
        return f"Task: {self.name}\nCompleted: {self.completed}"

    def complete(self):
        self.completed = True

print("----------------------------------")
print("Welcome to Task Manager")
print("If you want to exit, type 'exit'")
print("If you want to add a task, type 'add'")
print("If you want to complete a task, type 'complete'")
print("If you want to view your tasks, type 'view'")
print("----------------------------------")

def complete():
    print("Please enter the task name: ")
    task_name = input()
    for task in tasks:
        if task.name == task_name:
            task.complete()
            tasks.remove(task)
            completed_tasks.append(task)
            print("Task completed successfully!")
            return task
    return None

def add():
    print("Please enter the task name: ", end = "")
    task_name = input()
    task = Task(task_name)
    tasks.append(task)
    print("Task added successfully!")
    return task

def view():
    print("Please enter the task name:")
    task_name = input()
    if task_name == "all":
        for task in tasks:
            print("----------------------------------")
            print(task)
            print("----------------------------------")
        return None
    else:
        for task in tasks:
            if task.name == task_name:
                print("----------------------------------")
                print(task)
                print("----------------------------------")
                return task
        for task in completed_tasks:
            if task.name == task_name:
                print("----------------------------------")
                print(task)
                print("----------------------------------")
                return task
        return None


tasks = []
completed_tasks = []


while True:

    print("What would you like to do?")
    task_input = input()

    if task_input.lower() == 'exit':
        break

    if task_input.lower() == 'complete':
        complete()

    if task_input.lower() == 'add':
        add()

    if task_input.lower() == 'view':
        view()

    print("----------------------------------")
